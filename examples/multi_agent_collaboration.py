#!/usr/bin/env python3
"""
Multi-Agent Collaboration Example

This example demonstrates how multiple AI agents can collaborate using
the AI Collaboration Framework Builder Skill.

Scenario: Three agents (Architect, Engineer, QA) work together to build
and optimize a framework.
"""

import json
from datetime import datetime
from typing import List

# Simulated imports (in real scenario, import from the Skill)
class SimulatedSkill:
    """Simulated Skill for demonstration purposes."""
    
    def handle_request(self, request):
        """Simulate handling a request."""
        print(f"\n📨 Skill received request from {request['agent_metadata']['agent_name']}")
        print(f"   Capability: {request['capability']}")
        print(f"   Parameters: {json.dumps(request['parameters'], indent=2)}")
        
        # Simulate processing
        return {
            "request_id": request["request_id"],
            "message_type": "response",
            "status": "success",
            "data": {
                "framework_path": "/home/ubuntu/projects/my-framework",
                "files_created": 15,
                "lines_of_code": 2500,
                "suggestions": ["Add caching", "Improve error handling"]
            },
            "timestamp": datetime.now().isoformat()
        }


class Agent:
    """Represents an AI Agent."""
    
    def __init__(self, agent_id: str, name: str, role: str):
        self.agent_id = agent_id
        self.name = name
        self.role = role
        self.metadata = {
            "agent_id": agent_id,
            "agent_name": name,
            "agent_role": role,
            "version": "1.0.0"
        }
        self.messages_sent = []
        self.messages_received = []
    
    def create_request(self, request_id: str, capability: str, parameters: dict, context: dict = None) -> dict:
        """Create a request to the Skill."""
        request = {
            "request_id": request_id,
            "agent_metadata": self.metadata,
            "capability": capability,
            "parameters": parameters,
            "context": context or {},
            "timestamp": datetime.now().isoformat()
        }
        self.messages_sent.append(request)
        return request
    
    def receive_message(self, message: dict):
        """Receive a message from another agent or Skill."""
        self.messages_received.append(message)
    
    def print_status(self):
        """Print agent status."""
        print(f"\n👤 Agent: {self.name} ({self.role})")
        print(f"   ID: {self.agent_id}")
        print(f"   Messages Sent: {len(self.messages_sent)}")
        print(f"   Messages Received: {len(self.messages_received)}")


class SharedContext:
    """Shared context for multi-agent collaboration."""
    
    def __init__(self, context_id: str):
        self.context_id = context_id
        self.agents: List[dict] = []
        self.decisions: List[dict] = []
        self.risks: List[dict] = []
        self.feedback: List[dict] = []
        self.created_at = datetime.now().isoformat()
    
    def add_agent(self, agent: Agent):
        """Add an agent to the context."""
        self.agents.append(agent.metadata)
    
    def add_decision(self, agent_id: str, decision: str, reasoning: str):
        """Record a decision."""
        self.decisions.append({
            "agent_id": agent_id,
            "decision": decision,
            "reasoning": reasoning,
            "timestamp": datetime.now().isoformat()
        })
    
    def add_risk(self, agent_id: str, risk: str, severity: str, mitigation: str):
        """Record a risk."""
        self.risks.append({
            "agent_id": agent_id,
            "risk": risk,
            "severity": severity,
            "mitigation": mitigation,
            "timestamp": datetime.now().isoformat()
        })
    
    def add_feedback(self, from_agent_id: str, to_agent_id: str, feedback: str):
        """Add feedback."""
        self.feedback.append({
            "from_agent": from_agent_id,
            "to_agent": to_agent_id,
            "feedback": feedback,
            "timestamp": datetime.now().isoformat()
        })
    
    def to_dict(self) -> dict:
        """Convert to dictionary."""
        return {
            "context_id": self.context_id,
            "agents": self.agents,
            "decisions": self.decisions,
            "risks": self.risks,
            "feedback": self.feedback,
            "created_at": self.created_at
        }
    
    def print_summary(self):
        """Print context summary."""
        print(f"\n📊 Shared Context: {self.context_id}")
        print(f"   Agents: {len(self.agents)}")
        print(f"   Decisions: {len(self.decisions)}")
        print(f"   Risks: {len(self.risks)}")
        print(f"   Feedback Items: {len(self.feedback)}")
        
        if self.decisions:
            print(f"\n   📋 Decisions:")
            for decision in self.decisions:
                print(f"      - {decision['decision']} ({decision['agent_id']})")
        
        if self.risks:
            print(f"\n   ⚠️  Risks:")
            for risk in self.risks:
                print(f"      - {risk['risk']} [{risk['severity']}]")
        
        if self.feedback:
            print(f"\n   💬 Feedback:")
            for fb in self.feedback:
                print(f"      - {fb['from_agent']} → {fb['to_agent']}: {fb['feedback']}")


def scenario_1_sequential_collaboration():
    """
    Scenario 1: Sequential Collaboration
    
    Architect → Engineer → QA
    
    Each agent works on the project in sequence, passing results to the next.
    """
    print("\n" + "="*70)
    print("🎯 SCENARIO 1: Sequential Collaboration")
    print("="*70)
    
    # Create agents
    architect = Agent("agent_001", "Alice (Architect)", "System Architect")
    engineer = Agent("agent_002", "Bob (Engineer)", "Framework Engineer")
    qa = Agent("agent_003", "Charlie (QA)", "QA Engineer")
    
    # Create Skill
    skill = SimulatedSkill()
    
    # Create shared context
    context = SharedContext("project_seq_001")
    context.add_agent(architect)
    context.add_agent(engineer)
    context.add_agent(qa)
    
    # Phase 1: Architect designs
    print("\n📐 Phase 1: Architect designing framework...")
    design_request = architect.create_request(
        request_id="req_001",
        capability="build_framework",
        parameters={
            "project_name": "my-framework",
            "base_path": "/home/ubuntu/projects",
            "phase": "design"
        },
        context={"shared_context_id": context.context_id}
    )
    design_response = skill.handle_request(design_request)
    architect.receive_message(design_response)
    
    context.add_decision(
        agent_id=architect.agent_id,
        decision="Use microservices architecture",
        reasoning="Better scalability and maintainability"
    )
    
    # Phase 2: Engineer implements
    print("\n⚙️  Phase 2: Engineer implementing framework...")
    impl_request = engineer.create_request(
        request_id="req_002",
        capability="implement_core_systems",
        parameters={
            "design": design_response["data"],
            "phase": "implementation"
        },
        context={
            "shared_context_id": context.context_id,
            "previous_phase": "design"
        }
    )
    impl_response = skill.handle_request(impl_request)
    engineer.receive_message(impl_response)
    
    context.add_decision(
        agent_id=engineer.agent_id,
        decision="Use async/await for concurrency",
        reasoning="Better performance and code clarity"
    )
    
    # Phase 3: QA optimizes
    print("\n🧪 Phase 3: QA optimizing framework...")
    qa_request = qa.create_request(
        request_id="req_003",
        capability="optimize_framework",
        parameters={
            "implementation": impl_response["data"],
            "phase": "qa"
        },
        context={
            "shared_context_id": context.context_id,
            "previous_phases": ["design", "implementation"]
        }
    )
    qa_response = skill.handle_request(qa_request)
    qa.receive_message(qa_response)
    
    context.add_feedback(
        from_agent_id=qa.agent_id,
        to_agent_id=engineer.agent_id,
        feedback="Consider adding caching for better performance"
    )
    
    # Print results
    print("\n✅ Sequential collaboration completed!")
    architect.print_status()
    engineer.print_status()
    qa.print_status()
    context.print_summary()


def scenario_2_parallel_collaboration():
    """
    Scenario 2: Parallel Collaboration
    
    Multiple agents work on different components simultaneously,
    sharing context and coordinating through shared context.
    """
    print("\n" + "="*70)
    print("🎯 SCENARIO 2: Parallel Collaboration")
    print("="*70)
    
    # Create agents
    backend_engineer = Agent("agent_004", "David (Backend)", "Backend Engineer")
    frontend_engineer = Agent("agent_005", "Eve (Frontend)", "Frontend Engineer")
    docs_writer = Agent("agent_006", "Frank (Docs)", "Documentation Writer")
    
    # Create Skill
    skill = SimulatedSkill()
    
    # Create shared context
    context = SharedContext("project_par_001")
    context.add_agent(backend_engineer)
    context.add_agent(frontend_engineer)
    context.add_agent(docs_writer)
    
    print("\n🔄 Starting parallel work on different components...")
    
    # Backend work
    print("\n🔧 Backend Engineer working on backend...")
    backend_request = backend_engineer.create_request(
        request_id="req_004",
        capability="implement_core_systems",
        parameters={"component": "backend"},
        context={"shared_context_id": context.context_id}
    )
    backend_response = skill.handle_request(backend_request)
    backend_engineer.receive_message(backend_response)
    
    context.add_decision(
        agent_id=backend_engineer.agent_id,
        decision="Use FastAPI for REST API",
        reasoning="High performance and easy to use"
    )
    
    # Frontend work
    print("\n🎨 Frontend Engineer working on frontend...")
    frontend_request = frontend_engineer.create_request(
        request_id="req_005",
        capability="implement_core_systems",
        parameters={"component": "frontend"},
        context={"shared_context_id": context.context_id}
    )
    frontend_response = skill.handle_request(frontend_request)
    frontend_engineer.receive_message(frontend_response)
    
    context.add_decision(
        agent_id=frontend_engineer.agent_id,
        decision="Use React with TypeScript",
        reasoning="Type safety and component reusability"
    )
    
    # Documentation work
    print("\n📚 Documentation Writer working on documentation...")
    docs_request = docs_writer.create_request(
        request_id="req_006",
        capability="create_documentation",
        parameters={
            "components": ["backend", "frontend"],
            "style": "comprehensive"
        },
        context={"shared_context_id": context.context_id}
    )
    docs_response = skill.handle_request(docs_request)
    docs_writer.receive_message(docs_response)
    
    # Add risks identified by parallel work
    context.add_risk(
        agent_id=backend_engineer.agent_id,
        risk="API versioning complexity",
        severity="medium",
        mitigation="Implement semantic versioning from the start"
    )
    
    context.add_risk(
        agent_id=frontend_engineer.agent_id,
        risk="State management complexity",
        severity="medium",
        mitigation="Use Redux or Zustand for state management"
    )
    
    # Add cross-team feedback
    context.add_feedback(
        from_agent_id=frontend_engineer.agent_id,
        to_agent_id=backend_engineer.agent_id,
        feedback="Need better error messages in API responses"
    )
    
    context.add_feedback(
        from_agent_id=docs_writer.agent_id,
        to_agent_id=backend_engineer.agent_id,
        feedback="Please provide API examples in the code"
    )
    
    # Print results
    print("\n✅ Parallel collaboration completed!")
    backend_engineer.print_status()
    frontend_engineer.print_status()
    docs_writer.print_status()
    context.print_summary()


def scenario_3_feedback_loop():
    """
    Scenario 3: Feedback Loop
    
    An agent creates something, another agent reviews it,
    and the first agent refines based on feedback.
    """
    print("\n" + "="*70)
    print("🎯 SCENARIO 3: Feedback Loop")
    print("="*70)
    
    # Create agents
    creator = Agent("agent_007", "Grace (Creator)", "Framework Creator")
    reviewer = Agent("agent_008", "Henry (Reviewer)", "Code Reviewer")
    
    # Create Skill
    skill = SimulatedSkill()
    
    # Create shared context
    context = SharedContext("project_feedback_001")
    context.add_agent(creator)
    context.add_agent(reviewer)
    
    # Round 1: Create
    print("\n🎯 Round 1: Creator building initial framework...")
    create_request = creator.create_request(
        request_id="req_007",
        capability="build_framework",
        parameters={"project_name": "my-framework"},
        context={"shared_context_id": context.context_id}
    )
    create_response = skill.handle_request(create_request)
    creator.receive_message(create_response)
    
    # Round 2: Review
    print("\n👀 Round 2: Reviewer analyzing framework...")
    review_request = reviewer.create_request(
        request_id="req_008",
        capability="optimize_framework",
        parameters={"framework": create_response["data"]},
        context={"shared_context_id": context.context_id}
    )
    review_response = skill.handle_request(review_request)
    reviewer.receive_message(review_response)
    
    context.add_feedback(
        from_agent_id=reviewer.agent_id,
        to_agent_id=creator.agent_id,
        feedback="Add more error handling and logging"
    )
    
    context.add_feedback(
        from_agent_id=reviewer.agent_id,
        to_agent_id=creator.agent_id,
        feedback="Consider adding performance benchmarks"
    )
    
    # Round 3: Refine
    print("\n🔧 Round 3: Creator refining based on feedback...")
    refine_request = creator.create_request(
        request_id="req_009",
        capability="optimize_framework",
        parameters={
            "framework": create_response["data"],
            "feedback": review_response["data"].get("suggestions")
        },
        context={"shared_context_id": context.context_id}
    )
    refine_response = skill.handle_request(refine_request)
    creator.receive_message(refine_response)
    
    context.add_feedback(
        from_agent_id=creator.agent_id,
        to_agent_id=reviewer.agent_id,
        feedback="Improvements made based on your suggestions"
    )
    
    # Print results
    print("\n✅ Feedback loop completed!")
    creator.print_status()
    reviewer.print_status()
    context.print_summary()


def main():
    """Run all scenarios."""
    print("\n" + "="*70)
    print("🚀 MULTI-AGENT COLLABORATION EXAMPLES")
    print("="*70)
    print("\nThis script demonstrates how multiple AI agents can collaborate")
    print("using the AI Collaboration Framework Builder Skill.")
    
    # Run scenarios
    scenario_1_sequential_collaboration()
    scenario_2_parallel_collaboration()
    scenario_3_feedback_loop()
    
    # Final summary
    print("\n" + "="*70)
    print("✅ ALL SCENARIOS COMPLETED")
    print("="*70)
    print("\n📊 Summary:")
    print("  ✓ Sequential collaboration: Agents work in sequence")
    print("  ✓ Parallel collaboration: Agents work simultaneously")
    print("  ✓ Feedback loops: Agents provide feedback for refinement")
    print("\n🎯 The Skill successfully supports all collaboration patterns!")


if __name__ == "__main__":
    main()
