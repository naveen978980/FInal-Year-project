# Import required components
from uuid import uuid4
from app.schemas.constraints import ConstraintContract
from app.orchestration.agent_manager import AgentManager
from app.orchestration.state_manager import StateManager
from app.orchestration.execution_logger import ExecutionLogger
from app.orchestration.checkpoint_manager import CheckpointManager
from app.orchestration.recovery_manager import RecoveryManager

# Import Fault Injector
from app.injection.fault_injector import FaultInjector


# Custom exception for simulated crashes
class SimulatedCrash(Exception):

    def __init__(self, message, run_id, checkpoint_id):
        super().__init__(message)
        self.run_id = run_id
        self.checkpoint_id = checkpoint_id


# Controls the complete multi-agent workflow
class WorkflowEngine:

    def __init__(self):

        # Initialise workflow components
        self.agent_manager = AgentManager()
        self.state_manager = StateManager()
        self.logger = ExecutionLogger()
        self.checkpoint_manager = CheckpointManager()
        self.recovery_manager = RecoveryManager()

        # Initialise fault injector
        self.fault_injector = FaultInjector()

    # --------------------------------------------------
    # START A NEW WORKFLOW
    # --------------------------------------------------

    def execute_workflow(
    self,
    user_prompt: str,
    constraints: ConstraintContract = None,
    simulate_crash_after: str = None,
    fault_type: str = None,
    fault_target_agent: str = "Research Agent",
    altered_handoff_content: str = None
    ):

        # Create initial workflow state
        state = self.state_manager.create_state(
    user_prompt,
    constraints
)

        # Mark workflow as running
        self.state_manager.update_status(state, "running")

        # Record workflow start
        self.logger.log_event(state, "workflow_started")

        print("\n========== WORKFLOW STARTED ==========")
        print("Run ID:", state.run_id)

        # Execute agents
        return self._run_agents(
            state,
            simulate_crash_after,
            fault_type,
            fault_target_agent,
            altered_handoff_content
        )

    # --------------------------------------------------
    # FAULT INJECTION
    # --------------------------------------------------

    def _apply_fault(
        self,
        state,
        agent_name,
        fault_type,
        fault_target_agent,
        altered_handoff_content
    ):

        # Inject a fault only after the selected source agent
        if agent_name != fault_target_agent:
            return

        if fault_type is None:
            return

        print("\n========== FAULT INJECTION ==========")

        # Context truncation
        if fault_type == "context_truncation":

            self.fault_injector.inject_context_truncation(
                state,
                target_agent=agent_name
            )

        # Altered handoff
        elif fault_type == "altered_handoff":

            if altered_handoff_content is None:
                raise ValueError(
                    "altered_handoff_content is required "
                    "for altered_handoff."
                )

            self.fault_injector.inject_altered_handoff(
                state,
                source_agent=agent_name,
                altered_content=altered_handoff_content
            )

        else:

            raise ValueError(
                f"Unsupported fault type: {fault_type}"
            )

        # Save fault information in workflow metadata
        state.metadata["injected_faults"] = (
            self.fault_injector.get_fault_history()
        )

        # Record fault injection in execution history
        self.logger.log_event(
            state,
            "fault_injected",
            agent=agent_name,
            data={
                "fault_type": fault_type,
                "target_agent": agent_name
            }
        )

    # --------------------------------------------------
    # EXECUTE AGENTS
    # --------------------------------------------------

    def _run_agents(
        self,
        state,
        simulate_crash_after=None,
        fault_type=None,
        fault_target_agent="Research Agent",
        altered_handoff_content=None
    ):

        execution_order = self.agent_manager.get_execution_order()

        # Determine input for the next agent
        if state.completed_agents:

            previous_output = state.agent_outputs[
                state.completed_agents[-1]
            ]

        else:

            previous_output = state.user_prompt

        try:

            # Continue from the saved agent index
            for index in range(
                state.next_agent_index,
                len(execution_order)
            ):

                agent_name = execution_order[index]

                # Retrieve the required agent
                agent = self.agent_manager.get_agent(agent_name)

                if agent is None:
                    raise ValueError(
                        f"Agent not found: {agent_name}"
                    )

                # Update current agent
                self.state_manager.set_current_agent(
                    state,
                    agent_name
                )

                # Record agent start
                self.logger.log_event(
                    state,
                    "agent_started",
                    agent=agent_name
                )

                try:

                    # Execute agent
                    output = agent.execute(previous_output)

                    # Save agent output
                    self.state_manager.update_agent_output(
                        state,
                        agent_name,
                        output
                    )

                    # Update next agent index
                    state.next_agent_index = index + 1

                    # Record successful execution
                    self.logger.log_event(
                        state,
                        "agent_completed",
                        agent=agent_name,
                        data={
                            "output_type": type(output).__name__
                        }
                    )

                except Exception as agent_error:

                    # Record agent failure
                    self.logger.log_event(
                        state,
                        "agent_failed",
                        agent=agent_name,
                        data={"error": str(agent_error)}
                    )

                    raise

                # Apply the selected fault, if configured
                self._apply_fault(
                    state,
                    agent_name,
                    fault_type,
                    fault_target_agent,
                    altered_handoff_content
                )

                # Pass the possibly modified output
                # to the next agent
                previous_output = state.agent_outputs[agent_name]

                # Generate checkpoint ID
                checkpoint_id = str(uuid4())

                # Save checkpoint
                self.checkpoint_manager.save_checkpoint(
                    state,
                    checkpoint_id
                )

                # Simulate crash after selected agent
                if agent_name == simulate_crash_after:

                    print("\n[CRASH] Simulated system crash!")

                    raise SimulatedCrash(
                        f"Crash after {agent_name}",
                        state.run_id,
                        checkpoint_id
                    )

            # Mark workflow as completed
            self.state_manager.update_status(
                state,
                "completed"
            )

            # Record workflow completion
            self.logger.log_event(
                state,
                "workflow_completed"
            )

            print("\n========== WORKFLOW COMPLETED ==========")

            return state

        except SimulatedCrash:
            raise

        except Exception as error:

            # Mark workflow as failed
            self.state_manager.update_status(
                state,
                "failed"
            )

            state.metadata["error"] = str(error)

            # Record workflow failure
            self.logger.log_event(
                state,
                "workflow_failed",
                data={"error": str(error)}
            )

            print("\nWORKFLOW FAILED:", error)

            raise

    # --------------------------------------------------
    # RESUME WORKFLOW
    # --------------------------------------------------

    def resume_workflow(
        self,
        checkpoint_id: str,
        run_id: str
    ):

        print("\n========== RECOVERY STARTED ==========")

        # Restore previous workflow state
        state = self.recovery_manager.recover_workflow(
            checkpoint_id,
            run_id
        )

        # Mark workflow as running
        self.state_manager.update_status(
            state,
            "running"
        )

        # Record recovery
        self.logger.log_event(
            state,
            "workflow_resumed"
        )

        print("\n========== RESUMING WORKFLOW ==========")

        # Continue remaining agents
        return self._run_agents(state)