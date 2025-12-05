from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict, Any, Optional
from collections import defaultdict, deque

app = FastAPI()

# Enable CORS for frontend integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],  # React default port
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pydantic models for request/response validation
class Node(BaseModel):
    id: str
    type: str
    position: Dict[str, float]
    data: Dict[str, Any] = {}

class Edge(BaseModel):
    id: Optional[str] = None
    source: str
    target: str
    sourceHandle: Optional[str] = None
    targetHandle: Optional[str] = None

class PipelineRequest(BaseModel):
    nodes: List[Node]
    edges: List[Edge]

class PipelineResponse(BaseModel):
    num_nodes: int
    num_edges: int
    is_dag: bool

@app.get('/')
def read_root():
    return {'Ping': 'Pong'}

@app.post('/pipelines/parse', response_model=PipelineResponse)
def parse_pipeline(pipeline: PipelineRequest):
    """
    Parse pipeline and check if it forms a Directed Acyclic Graph (DAG).
    
    Args:
        pipeline: PipelineRequest containing nodes and edges
        
    Returns:
        PipelineResponse with num_nodes, num_edges, and is_dag
    """
    try:
        nodes = pipeline.nodes
        edges = pipeline.edges
        
        # Calculate number of nodes and edges
        num_nodes = len(nodes)
        num_edges = len(edges)
        
        # Check if pipeline forms a DAG
        is_dag = check_dag(nodes, edges)
        
        return PipelineResponse(
            num_nodes=num_nodes,
            num_edges=num_edges,
            is_dag=is_dag
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error parsing pipeline: {str(e)}")

def check_dag(nodes: List[Node], edges: List[Edge]) -> bool:
    """
    Check if the pipeline forms a Directed Acyclic Graph (DAG).
    
    Uses Kahn's algorithm (topological sort) to detect cycles.
    A DAG has no cycles, so if we can complete topological sort,
    it's a DAG.
    
    Args:
        nodes: List of nodes in the pipeline
        edges: List of edges connecting nodes
        
    Returns:
        True if the graph is a DAG, False otherwise
    """
    if not nodes:
        return True  # Empty graph is considered a DAG
    
    if not edges:
        return True  # Graph with no edges is a DAG
    
    # Build adjacency list and in-degree map
    graph = defaultdict(list)
    in_degree = defaultdict(int)
    node_ids = {node.id for node in nodes}
    
    # Initialize in-degree for all nodes
    for node in nodes:
        in_degree[node.id] = 0
    
    # Build graph and calculate in-degrees
    for edge in edges:
        source = edge.source
        target = edge.target
        
        # Only consider edges between existing nodes
        if source in node_ids and target in node_ids:
            graph[source].append(target)
            in_degree[target] += 1
    
    # Kahn's algorithm: find nodes with no incoming edges
    queue = deque()
    for node_id in node_ids:
        if in_degree[node_id] == 0:
            queue.append(node_id)
    
    # Count nodes processed
    processed_count = 0
    
    # Process nodes
    while queue:
        current = queue.popleft()
        processed_count += 1
        
        # Reduce in-degree of neighbors
        for neighbor in graph[current]:
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)
    
    # If we processed all nodes, it's a DAG
    # If not, there's a cycle (some nodes have remaining in-degree > 0)
    return processed_count == len(node_ids)
