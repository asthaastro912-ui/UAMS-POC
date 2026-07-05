from langgraph.graph import StateGraph,END
from graph.state import UAMSState
from graph.routers import route_structural_validation,route_configuration_validation,route_ai_validation,route_approval,route_provision
from graph.nodes.initialize import initialize
from graph.nodes.structural_validation import structural_validation
from graph.nodes.configuration_validation import configuration_validation
from graph.nodes.knowledge_retrieval import knowledge_retrieval
from graph.nodes.ai_validation import ai_validation
from graph.nodes.risk_assessment import risk_assessment
from graph.nodes.approval_gateway import approval_gateway
from graph.nodes.provision_planner import provision_planner
from graph.nodes.automation import automation
from graph.nodes.jira import jira
from graph.nodes.audit import audit


workflow = StateGraph(UAMSState)

workflow.add_node("initialize", initialize )

workflow.add_node("structural_validation", structural_validation)

workflow.add_node("configuration_validation", configuration_validation)

workflow.add_node("knowledge_retrieval", knowledge_retrieval)

workflow.add_node("ai_validation", ai_validation)

workflow.add_node("risk_assessment",risk_assessment)

workflow.add_node("approval_gateway",approval_gateway)

workflow.add_node("provision_planner",provision_planner)

workflow.add_node("automation",automation)

workflow.add_node("jira",jira)

workflow.add_node("audit",audit)



workflow.set_entry_point("initialize")

workflow.add_edge(
    "initialize",
    "structural_validation"
)

workflow.add_conditional_edges(
    "structural_validation",
    route_structural_validation,
    {
        "configuration_validation":"configuration_validation",
        "request_changes":END
    
    }
)

workflow.add_conditional_edges(
    "configuration_validation",
    route_configuration_validation,
    {
        "knowledge_retrieval":"knowledge_retrieval",
        "request_changes":END
    }
)

workflow.add_edge(
    "knowledge_retrieval",
    "ai_validation"
)

workflow.add_conditional_edges(
    "ai_validation",
    route_ai_validation,
    {
        "risk_assessment":"risk_assessment",
        "request_changes":END
    }
)

workflow.add_edge(
    "risk_assessment",
    "approval_gateway"
)

workflow.add_conditional_edges(
    "approval_gateway",
    route_approval,
    {
        "provision_planner":"provision_planner",
        "end":END
    }
)

workflow.add_conditional_edges(
    "provision_planner",
    route_provision,
    {
        "automation":"automation",
        "jira":"jira",
        "end":END
    }
)


workflow.add_edge(
    "automation",
    "audit"
)

workflow.add_edge(
    "jira",
    "audit"
)

workflow.add_edge(
    "audit",
    END
)



graph = workflow.compile()