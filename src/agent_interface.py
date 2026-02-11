"""
Agent-Friendly Interface for AI Collaboration Framework Builder Skill

This module provides standardized interfaces that allow other AI agents
to use this Skill in a structured, type-safe manner.
"""

from dataclasses import dataclass, field, asdict
from enum import Enum
from typing import List, Dict, Any, Optional, Callable
from abc import ABC, abstractmethod
import json
from datetime import datetime


class SkillCapability(Enum):
    """Capabilities provided by this Skill."""
    BUILD_FRAMEWORK = "build_framework"
    IMPLEMENT_CORE_SYSTEMS = "implement_core_systems"
    CREATE_DOCUMENTATION = "create_documentation"
    PUBLISH_TO_GITHUB = "publish_to_github"
    OPTIMIZE_FRAMEWORK = "optimize_framework"
    ADD_CUSTOM_AGENTS = "add_custom_agents"
    INTEGRATE_EXTERNAL_SYSTEMS = "integrate_external_systems"


class MessageType(Enum):
    """Types of messages agents can send."""
    REQUEST = "request"
    RESPONSE = "response"
    ERROR = "error"
    STATUS = "status"
    FEEDBACK = "feedback"


@dataclass
class AgentMetadata:
    """Metadata about an agent using this Skill."""
    agent_id: str
    agent_name: str
    agent_role: str
    organization: Optional[str] = None
    version: str = "1.0.0"
    capabilities: List[str] = field(default_factory=list)


@dataclass
class SkillRequest:
    """A structured request from an agent to the Skill."""
    request_id: str
    agent_metadata: AgentMetadata
    capability: SkillCapability
    parameters: Dict[str, Any]
    context: Optional[Dict[str, Any]] = None
    timestamp: str = field(default_factory=lambda: datetime.now().isoformat())
    
    def to_json(self) -> str:
        """Convert to JSON for transmission."""
        data = asdict(self)
        data['capability'] = self.capability.value
        return json.dumps(data)
    
    @classmethod
    def from_json(cls, json_str: str) -> 'SkillRequest':
        """Create from JSON."""
        data = json.loads(json_str)
        data['capability'] = SkillCapability(data['capability'])
        data['agent_metadata'] = AgentMetadata(**data['agent_metadata'])
        return cls(**data)


@dataclass
class SkillResponse:
    """A structured response from the Skill to an agent."""
    request_id: str
    message_type: MessageType
    status: str  # "success", "error", "in_progress"
    data: Dict[str, Any] = field(default_factory=dict)
    error_message: Optional[str] = None
    timestamp: str = field(default_factory=lambda: datetime.now().isoformat())
    
    def to_json(self) -> str:
        """Convert to JSON for transmission."""
        data = asdict(self)
        data['message_type'] = self.message_type.value
        return json.dumps(data)
    
    @classmethod
    def from_json(cls, json_str: str) -> 'SkillResponse':
        """Create from JSON."""
        data = json.loads(json_str)
        data['message_type'] = MessageType(data['message_type'])
        return cls(**data)


@dataclass
class SharedContext:
    """Shared context between agents using this Skill."""
    context_id: str
    agents: List[AgentMetadata] = field(default_factory=list)
    shared_data: Dict[str, Any] = field(default_factory=dict)
    decisions: List[Dict[str, Any]] = field(default_factory=list)
    risks: List[Dict[str, Any]] = field(default_factory=list)
    feedback_history: List[Dict[str, Any]] = field(default_factory=list)
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())
    
    def add_agent(self, agent: AgentMetadata) -> None:
        """Add an agent to the shared context."""
        if agent not in self.agents:
            self.agents.append(agent)
    
    def add_decision(self, decision: Dict[str, Any]) -> None:
        """Record a decision in the shared context."""
        decision['timestamp'] = datetime.now().isoformat()
        self.decisions.append(decision)
    
    def add_risk(self, risk: Dict[str, Any]) -> None:
        """Record a risk in the shared context."""
        risk['timestamp'] = datetime.now().isoformat()
        self.risks.append(risk)
    
    def add_feedback(self, feedback: Dict[str, Any]) -> None:
        """Add feedback to the shared context."""
        feedback['timestamp'] = datetime.now().isoformat()
        self.feedback_history.append(feedback)
    
    def to_json(self) -> str:
        """Convert to JSON."""
        return json.dumps(asdict(self))


class SkillInterface(ABC):
    """
    Abstract base class for Skill interfaces.
    
    All Skill implementations should inherit from this to ensure
    compatibility with agent systems.
    """
    
    @abstractmethod
    def get_capabilities(self) -> List[SkillCapability]:
        """Return list of capabilities provided by this Skill."""
        pass
    
    @abstractmethod
    def handle_request(self, request: SkillRequest) -> SkillResponse:
        """Handle a request from an agent."""
        pass
    
    @abstractmethod
    def validate_request(self, request: SkillRequest) -> tuple[bool, Optional[str]]:
        """Validate a request before processing."""
        pass
    
    @abstractmethod
    def get_shared_context(self, context_id: str) -> Optional[SharedContext]:
        """Retrieve shared context for multi-agent collaboration."""
        pass
    
    @abstractmethod
    def update_shared_context(self, context: SharedContext) -> bool:
        """Update shared context."""
        pass


class AgentMessage:
    """
    Standardized message format for agent-to-agent communication.
    """
    
    def __init__(
        self,
        sender_id: str,
        receiver_id: str,
        message_type: str,
        content: Dict[str, Any],
        priority: str = "normal"
    ):
        self.sender_id = sender_id
        self.receiver_id = receiver_id
        self.message_type = message_type
        self.content = content
        self.priority = priority
        self.timestamp = datetime.now().isoformat()
        self.message_id = f"{sender_id}_{receiver_id}_{datetime.now().timestamp()}"
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            'message_id': self.message_id,
            'sender_id': self.sender_id,
            'receiver_id': self.receiver_id,
            'message_type': self.message_type,
            'content': self.content,
            'priority': self.priority,
            'timestamp': self.timestamp
        }
    
    def to_json(self) -> str:
        """Convert to JSON."""
        return json.dumps(self.to_dict())
    
    @classmethod
    def from_json(cls, json_str: str) -> 'AgentMessage':
        """Create from JSON."""
        data = json.loads(json_str)
        msg = cls(
            sender_id=data['sender_id'],
            receiver_id=data['receiver_id'],
            message_type=data['message_type'],
            content=data['content'],
            priority=data.get('priority', 'normal')
        )
        msg.timestamp = data['timestamp']
        msg.message_id = data['message_id']
        return msg


class SkillRegistry:
    """
    Registry for managing multiple Skill instances.
    
    Allows agents to discover and use different Skill implementations.
    """
    
    def __init__(self):
        self._skills: Dict[str, SkillInterface] = {}
        self._metadata: Dict[str, Dict[str, Any]] = {}
    
    def register_skill(
        self,
        skill_id: str,
        skill: SkillInterface,
        metadata: Optional[Dict[str, Any]] = None
    ) -> None:
        """Register a Skill."""
        self._skills[skill_id] = skill
        self._metadata[skill_id] = metadata or {}
    
    def get_skill(self, skill_id: str) -> Optional[SkillInterface]:
        """Get a Skill by ID."""
        return self._skills.get(skill_id)
    
    def list_skills(self) -> List[str]:
        """List all registered Skill IDs."""
        return list(self._skills.keys())
    
    def get_skill_metadata(self, skill_id: str) -> Optional[Dict[str, Any]]:
        """Get metadata for a Skill."""
        return self._metadata.get(skill_id)
    
    def find_skills_by_capability(self, capability: SkillCapability) -> List[str]:
        """Find Skills that provide a specific capability."""
        matching_skills = []
        for skill_id, skill in self._skills.items():
            if capability in skill.get_capabilities():
                matching_skills.append(skill_id)
        return matching_skills


class ConfigurationManager:
    """
    Manages Skill configuration for different use cases.
    """
    
    def __init__(self):
        self.config: Dict[str, Any] = {}
    
    def set_config(self, key: str, value: Any) -> None:
        """Set a configuration value."""
        self.config[key] = value
    
    def get_config(self, key: str, default: Any = None) -> Any:
        """Get a configuration value."""
        return self.config.get(key, default)
    
    def load_from_dict(self, config_dict: Dict[str, Any]) -> None:
        """Load configuration from a dictionary."""
        self.config.update(config_dict)
    
    def load_from_json(self, json_str: str) -> None:
        """Load configuration from JSON."""
        self.config.update(json.loads(json_str))
    
    def to_dict(self) -> Dict[str, Any]:
        """Export configuration as dictionary."""
        return self.config.copy()
    
    def to_json(self) -> str:
        """Export configuration as JSON."""
        return json.dumps(self.config)


class PluginSystem:
    """
    Plugin system for extending Skill functionality.
    """
    
    def __init__(self):
        self._plugins: Dict[str, Callable] = {}
    
    def register_plugin(self, name: str, plugin: Callable) -> None:
        """Register a plugin."""
        self._plugins[name] = plugin
    
    def unregister_plugin(self, name: str) -> None:
        """Unregister a plugin."""
        if name in self._plugins:
            del self._plugins[name]
    
    def execute_plugin(self, name: str, *args, **kwargs) -> Any:
        """Execute a plugin."""
        if name not in self._plugins:
            raise ValueError(f"Plugin '{name}' not found")
        return self._plugins[name](*args, **kwargs)
    
    def list_plugins(self) -> List[str]:
        """List all registered plugins."""
        return list(self._plugins.keys())


class ErrorHandler:
    """
    Centralized error handling for agent communication.
    """
    
    @staticmethod
    def create_error_response(
        request_id: str,
        error_type: str,
        error_message: str,
        details: Optional[Dict[str, Any]] = None
    ) -> SkillResponse:
        """Create an error response."""
        return SkillResponse(
            request_id=request_id,
            message_type=MessageType.ERROR,
            status="error",
            error_message=f"{error_type}: {error_message}",
            data=details or {}
        )
    
    @staticmethod
    def handle_exception(
        request_id: str,
        exception: Exception,
        details: Optional[Dict[str, Any]] = None
    ) -> SkillResponse:
        """Handle an exception and create error response."""
        return ErrorHandler.create_error_response(
            request_id=request_id,
            error_type=type(exception).__name__,
            error_message=str(exception),
            details=details
        )


class PerformanceMonitor:
    """
    Monitors performance metrics for Skill operations.
    """
    
    def __init__(self):
        self.metrics: Dict[str, List[float]] = {}
    
    def record_operation(self, operation_name: str, duration_ms: float) -> None:
        """Record an operation's duration."""
        if operation_name not in self.metrics:
            self.metrics[operation_name] = []
        self.metrics[operation_name].append(duration_ms)
    
    def get_average_duration(self, operation_name: str) -> Optional[float]:
        """Get average duration for an operation."""
        if operation_name not in self.metrics or not self.metrics[operation_name]:
            return None
        return sum(self.metrics[operation_name]) / len(self.metrics[operation_name])
    
    def get_metrics_summary(self) -> Dict[str, Dict[str, float]]:
        """Get summary of all metrics."""
        summary = {}
        for op_name, durations in self.metrics.items():
            if durations:
                summary[op_name] = {
                    'average_ms': sum(durations) / len(durations),
                    'min_ms': min(durations),
                    'max_ms': max(durations),
                    'count': len(durations)
                }
        return summary


# Skill metadata for agent discovery
SKILL_METADATA = {
    'skill_id': 'ai-collaboration-framework-builder',
    'version': '2.0.0',
    'name': 'AI Collaboration Framework Builder',
    'description': 'Build production-grade AI multi-agent collaboration frameworks',
    'author': 'AI Collaboration Framework Team',
    'license': 'MIT',
    'capabilities': [
        SkillCapability.BUILD_FRAMEWORK.value,
        SkillCapability.IMPLEMENT_CORE_SYSTEMS.value,
        SkillCapability.CREATE_DOCUMENTATION.value,
        SkillCapability.PUBLISH_TO_GITHUB.value,
        SkillCapability.OPTIMIZE_FRAMEWORK.value,
        SkillCapability.ADD_CUSTOM_AGENTS.value,
        SkillCapability.INTEGRATE_EXTERNAL_SYSTEMS.value,
    ],
    'supported_agents': [
        'skill_architect',
        'framework_engineer',
        'documentation_expert',
        'qa_engineer',
        'custom_agents'
    ],
    'api_version': '2.0.0',
    'min_python_version': '3.8',
    'dependencies': [
        'crewai>=0.1.0',
        'langchain>=0.1.0',
        'pydantic>=2.0.0'
    ]
}
