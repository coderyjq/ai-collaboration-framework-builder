# Agent Integration Guide

## 📖 Introduction

This guide explains how to integrate the **AI Collaboration Framework Builder Skill** with other AI agents. The Skill is designed to be agent-friendly, providing standardized interfaces for seamless multi-agent collaboration.

---

## 🎯 Quick Start for Agents

### Step 1: Import the Skill Interface

```python
from ai_collaboration_framework_builder.src.agent_interface import (
    SkillRequest,
    SkillResponse,
    AgentMetadata,
    SkillCapability,
    SharedContext,
    AgentMessage
)
```

### Step 2: Create Agent Metadata

```python
agent_metadata = AgentMetadata(
    agent_id="agent_001",
    agent_name="My AI Agent",
    agent_role="Developer",
    organization="My Company",
    version="1.0.0",
    capabilities=["build_framework", "implement_core_systems"]
)
```

### Step 3: Create a Skill Request

```python
request = SkillRequest(
    request_id="req_001",
    agent_metadata=agent_metadata,
    capability=SkillCapability.BUILD_FRAMEWORK,
    parameters={
        "project_name": "my-framework",
        "base_path": "/home/ubuntu/projects",
        "include_docs": True,
        "include_tests": True
    }
)
```

### Step 4: Send Request and Handle Response

```python
# Send request to Skill
response = skill_instance.handle_request(request)

# Check response
if response.status == "success":
    print(f"Framework created successfully!")
    print(f"Data: {response.data}")
else:
    print(f"Error: {response.error_message}")
```

---

## 🔄 Multi-Agent Collaboration Patterns

### Pattern 1: Sequential Collaboration

Multiple agents work on the same project in sequence:

```
Agent 1 (Architect) → Agent 2 (Engineer) → Agent 3 (QA)
```

**Implementation:**

```python
# Agent 1: Design phase
design_request = SkillRequest(
    request_id="req_001",
    agent_metadata=architect_metadata,
    capability=SkillCapability.BUILD_FRAMEWORK,
    parameters={"phase": "design"}
)
design_response = skill.handle_request(design_request)

# Agent 2: Implementation phase
impl_request = SkillRequest(
    request_id="req_002",
    agent_metadata=engineer_metadata,
    capability=SkillCapability.IMPLEMENT_CORE_SYSTEMS,
    parameters={
        "design": design_response.data,
        "phase": "implementation"
    },
    context={"previous_phase": "design"}
)
impl_response = skill.handle_request(impl_request)

# Agent 3: QA phase
qa_request = SkillRequest(
    request_id="req_003",
    agent_metadata=qa_metadata,
    capability=SkillCapability.OPTIMIZE_FRAMEWORK,
    parameters={
        "implementation": impl_response.data,
        "phase": "qa"
    },
    context={"previous_phases": ["design", "implementation"]}
)
qa_response = skill.handle_request(qa_request)
```

### Pattern 2: Parallel Collaboration

Multiple agents work on different aspects simultaneously:

```
Agent 1 (Backend)  ┐
Agent 2 (Frontend) ├→ Shared Context → Agent 3 (Integrator)
Agent 3 (Docs)     ┘
```

**Implementation:**

```python
# Create shared context
context = SharedContext(context_id="project_001")

# Agent 1: Build backend
backend_request = SkillRequest(
    request_id="req_001",
    agent_metadata=backend_agent,
    capability=SkillCapability.IMPLEMENT_CORE_SYSTEMS,
    parameters={"component": "backend"},
    context={"shared_context_id": context.context_id}
)

# Agent 2: Build frontend
frontend_request = SkillRequest(
    request_id="req_002",
    agent_metadata=frontend_agent,
    capability=SkillCapability.IMPLEMENT_CORE_SYSTEMS,
    parameters={"component": "frontend"},
    context={"shared_context_id": context.context_id}
)

# Agent 3: Build documentation
docs_request = SkillRequest(
    request_id="req_003",
    agent_metadata=docs_agent,
    capability=SkillCapability.CREATE_DOCUMENTATION,
    parameters={"components": ["backend", "frontend"]},
    context={"shared_context_id": context.context_id}
)

# Execute in parallel
responses = [
    skill.handle_request(backend_request),
    skill.handle_request(frontend_request),
    skill.handle_request(docs_request)
]
```

### Pattern 3: Feedback Loop

Agents provide feedback to improve the Skill output:

```
Agent 1 (Create) → Agent 2 (Review) → Feedback → Agent 1 (Refine)
```

**Implementation:**

```python
# Initial creation
create_request = SkillRequest(
    request_id="req_001",
    agent_metadata=creator_agent,
    capability=SkillCapability.BUILD_FRAMEWORK,
    parameters={"project_name": "my-framework"}
)
create_response = skill.handle_request(create_request)

# Review and feedback
review_request = SkillRequest(
    request_id="req_002",
    agent_metadata=reviewer_agent,
    capability=SkillCapability.OPTIMIZE_FRAMEWORK,
    parameters={"framework": create_response.data}
)
review_response = skill.handle_request(review_request)

# Add feedback to shared context
context.add_feedback({
    "reviewer": reviewer_agent.agent_id,
    "feedback": review_response.data.get("suggestions"),
    "severity": "medium"
})

# Refine based on feedback
refine_request = SkillRequest(
    request_id="req_003",
    agent_metadata=creator_agent,
    capability=SkillCapability.OPTIMIZE_FRAMEWORK,
    parameters={
        "framework": create_response.data,
        "feedback": review_response.data.get("suggestions")
    }
)
refine_response = skill.handle_request(refine_request)
```

---

## 📊 Shared Context Usage

The Shared Context allows agents to collaborate effectively by sharing information:

```python
# Create shared context
context = SharedContext(context_id="project_001")

# Add agents to context
context.add_agent(agent1_metadata)
context.add_agent(agent2_metadata)

# Share decisions
context.add_decision({
    "agent_id": agent1_metadata.agent_id,
    "decision": "Use microservices architecture",
    "reasoning": "Better scalability and maintainability"
})

# Record risks
context.add_risk({
    "agent_id": agent2_metadata.agent_id,
    "risk": "Performance degradation with 1000+ agents",
    "severity": "high",
    "mitigation": "Implement caching and load balancing"
})

# Add feedback
context.add_feedback({
    "from_agent": agent1_metadata.agent_id,
    "to_agent": agent2_metadata.agent_id,
    "feedback": "Consider adding monitoring capabilities",
    "type": "suggestion"
})

# Retrieve context in requests
request = SkillRequest(
    request_id="req_001",
    agent_metadata=agent_metadata,
    capability=SkillCapability.BUILD_FRAMEWORK,
    parameters={...},
    context={"shared_context": context.to_json()}
)
```

---

## 🔌 Message Format Specification

### SkillRequest Format

```json
{
  "request_id": "req_001",
  "agent_metadata": {
    "agent_id": "agent_001",
    "agent_name": "My Agent",
    "agent_role": "Developer",
    "organization": "My Company",
    "version": "1.0.0",
    "capabilities": ["build_framework"]
  },
  "capability": "build_framework",
  "parameters": {
    "project_name": "my-framework",
    "base_path": "/home/ubuntu/projects"
  },
  "context": {
    "shared_context_id": "ctx_001"
  },
  "timestamp": "2026-02-11T10:30:00.000Z"
}
```

### SkillResponse Format

```json
{
  "request_id": "req_001",
  "message_type": "response",
  "status": "success",
  "data": {
    "framework_path": "/home/ubuntu/projects/my-framework",
    "files_created": 15,
    "total_lines": 2500
  },
  "error_message": null,
  "timestamp": "2026-02-11T10:30:05.000Z"
}
```

### AgentMessage Format

```json
{
  "message_id": "msg_001",
  "sender_id": "agent_001",
  "receiver_id": "agent_002",
  "message_type": "request_feedback",
  "content": {
    "request_id": "req_001",
    "feedback_type": "suggestion",
    "message": "Consider adding caching"
  },
  "priority": "normal",
  "timestamp": "2026-02-11T10:30:00.000Z"
}
```

---

## 🛠️ Advanced Usage

### Using the Skill Registry

```python
from ai_collaboration_framework_builder.src.agent_interface import SkillRegistry

# Create registry
registry = SkillRegistry()

# Register Skill
registry.register_skill(
    "ai-collaboration-framework-builder",
    skill_instance,
    metadata={"version": "2.0.0"}
)

# Discover Skills by capability
framework_builders = registry.find_skills_by_capability(
    SkillCapability.BUILD_FRAMEWORK
)

# Get Skill
skill = registry.get_skill("ai-collaboration-framework-builder")
```

### Using Configuration Manager

```python
from ai_collaboration_framework_builder.src.agent_interface import ConfigurationManager

# Create config manager
config = ConfigurationManager()

# Set configuration
config.set_config("max_agents", 100)
config.set_config("timeout_seconds", 300)
config.set_config("enable_caching", True)

# Load from JSON
config.load_from_json("""
{
  "github_token": "ghp_xxx",
  "default_branch": "main",
  "auto_publish": true
}
""")

# Export configuration
exported = config.to_dict()
```

### Using Plugin System

```python
from ai_collaboration_framework_builder.src.agent_interface import PluginSystem

# Create plugin system
plugins = PluginSystem()

# Register custom plugin
def custom_validator(framework):
    # Custom validation logic
    return framework.is_valid()

plugins.register_plugin("custom_validator", custom_validator)

# Execute plugin
result = plugins.execute_plugin("custom_validator", framework)
```

### Error Handling

```python
from ai_collaboration_framework_builder.src.agent_interface import ErrorHandler

try:
    response = skill.handle_request(request)
except Exception as e:
    error_response = ErrorHandler.handle_exception(
        request_id=request.request_id,
        exception=e,
        details={"context": "framework_building"}
    )
    print(error_response.error_message)
```

### Performance Monitoring

```python
from ai_collaboration_framework_builder.src.agent_interface import PerformanceMonitor

# Create monitor
monitor = PerformanceMonitor()

# Record operations
import time
start = time.time()
# ... do operation ...
duration = (time.time() - start) * 1000
monitor.record_operation("build_framework", duration)

# Get metrics
summary = monitor.get_metrics_summary()
print(f"Average build time: {summary['build_framework']['average_ms']}ms")
```

---

## 📋 Capability Reference

| Capability | Description | Input Parameters | Output Data |
|------------|-------------|------------------|-------------|
| `BUILD_FRAMEWORK` | Create project structure | `project_name`, `base_path` | `framework_path`, `files_created` |
| `IMPLEMENT_CORE_SYSTEMS` | Implement framework systems | `systems`, `design` | `code_generated`, `lines_of_code` |
| `CREATE_DOCUMENTATION` | Generate documentation | `components`, `style` | `docs_path`, `pages_created` |
| `PUBLISH_TO_GITHUB` | Publish to GitHub | `repo_name`, `github_user` | `repo_url`, `status` |
| `OPTIMIZE_FRAMEWORK` | Optimize existing framework | `framework_path`, `metrics` | `improvements`, `metrics_after` |
| `ADD_CUSTOM_AGENTS` | Add custom Agent roles | `agent_specs` | `agents_created`, `code_generated` |
| `INTEGRATE_EXTERNAL_SYSTEMS` | Integrate external systems | `system_specs` | `integration_status`, `code_generated` |

---

## 🔐 Security Considerations

### Authentication

When using the Skill with sensitive operations (e.g., GitHub publishing):

```python
request = SkillRequest(
    request_id="req_001",
    agent_metadata=agent_metadata,
    capability=SkillCapability.PUBLISH_TO_GITHUB,
    parameters={
        "repo_name": "my-framework",
        "github_user": "myuser"
    },
    context={
        "auth_token": "ghp_xxx",  # Should be encrypted
        "auth_method": "token"
    }
)
```

### Data Privacy

- Always encrypt sensitive data in transit
- Use secure channels for agent communication
- Validate all inputs before processing
- Log security-relevant events

---

## 📚 Examples

### Example 1: Simple Framework Building

```python
# Agent requests framework building
request = SkillRequest(
    request_id="req_001",
    agent_metadata=my_agent,
    capability=SkillCapability.BUILD_FRAMEWORK,
    parameters={
        "project_name": "my-awesome-framework",
        "base_path": "/home/ubuntu/projects",
        "include_docs": True,
        "include_tests": True
    }
)

response = skill.handle_request(request)

if response.status == "success":
    print(f"✅ Framework created at {response.data['framework_path']}")
else:
    print(f"❌ Error: {response.error_message}")
```

### Example 2: Multi-Agent Collaboration

```python
# Multiple agents collaborate on framework optimization
agents = [architect_agent, engineer_agent, qa_agent]
context = SharedContext(context_id="project_001")

for agent in agents:
    context.add_agent(agent.metadata)

# Each agent performs their task
for agent in agents:
    request = SkillRequest(
        request_id=f"req_{agent.id}",
        agent_metadata=agent.metadata,
        capability=SkillCapability.OPTIMIZE_FRAMEWORK,
        parameters={"framework_path": "/path/to/framework"},
        context={"shared_context": context.to_json()}
    )
    
    response = skill.handle_request(request)
    context.add_feedback({
        "agent_id": agent.id,
        "feedback": response.data.get("suggestions")
    })
```

---

## 🐛 Troubleshooting

### Issue: Request Validation Fails

**Solution**: Ensure all required parameters are provided:

```python
# Validate before sending
is_valid, error_msg = skill.validate_request(request)
if not is_valid:
    print(f"Validation error: {error_msg}")
```

### Issue: Timeout on Large Operations

**Solution**: Increase timeout and use async operations:

```python
request = SkillRequest(
    ...,
    context={"timeout_seconds": 600}
)
```

### Issue: Shared Context Not Updating

**Solution**: Ensure context is properly updated:

```python
# Update context after each operation
updated = skill.update_shared_context(context)
if not updated:
    print("Failed to update shared context")
```

---

## 📞 Support

For issues or questions:
1. Check the troubleshooting section above
2. Review the BEST_PRACTICES.md guide
3. Check the API_REFERENCE.md for detailed specifications
4. Open an issue on GitHub

---

**Version**: 2.0.0
**Last Updated**: 2026-02-11
**Status**: Production Ready
