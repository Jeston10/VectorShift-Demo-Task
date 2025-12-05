# VectorShift Pipeline Builder

A visual pipeline workflow builder application that enables users to create, design, and validate data processing pipelines through an intuitive drag and drop interface. This full stack application combines a modern React frontend with a FastAPI backend to provide real time pipeline validation and Directed Acyclic Graph (DAG) verification.

## Overview

VectorShift Pipeline Builder is a technical assessment project that demonstrates a complete workflow visualization system. Users can construct complex data processing pipelines by connecting various node types, and the system validates that the resulting pipeline forms a valid Directed Acyclic Graph, ensuring no circular dependencies exist in the workflow.

## Project Architecture

The application consists of two main components:

**Frontend**: A React based single page application built with ReactFlow for interactive node based graph visualization. The interface provides a modern, responsive design with drag and drop functionality, real time connection management, and seamless user experience.

**Backend**: A FastAPI REST API service that receives pipeline configurations, validates the structure, and performs DAG verification using Kahn's topological sorting algorithm. The backend ensures data integrity and provides detailed feedback about pipeline validity.

## Features

Visual Pipeline Construction: Drag and drop nodes onto a canvas to build custom workflows

Multiple Node Types: Support for various node categories including Input/Output, Processing, Logic, and Data Flow operations

Real Time Validation: Submit pipelines to the backend for immediate validation and DAG verification

Interactive Interface: Modern UI with full screen mode, collapsible sidebar, and responsive design

Connection Management: Visual edge connections between nodes with support for multiple handles per node

Pipeline Analysis: Receive detailed feedback including node count, edge count, and DAG status

## Node Types

The application supports the following node categories:

**I/O Nodes**
- Input: Entry point for data into the pipeline
- Output: Exit point for processed data

**Processing Nodes**
- LLM: Large Language Model processing node
- Text: Text processing operations
- Transform: Data transformation operations

**Logic Nodes**
- Filter: Conditional filtering operations
- Condition: Conditional branching logic

**Data Flow Nodes**
- Merge: Combine multiple data streams
- Split: Divide data streams into multiple paths

## Prerequisites

Before installing and running the application, ensure you have the following software installed:

- Node.js version 14 or higher
- npm version 6 or higher
- Python version 3.8 or higher
- pip package manager

## Installation

### Backend Setup

Navigate to the backend directory:

```
cd backend
```

Create a virtual environment (recommended):

```
python m venv venv
```

Activate the virtual environment:

On Windows:
```
venv\Scripts\activate
```

On macOS/Linux:
```
source venv/bin/activate
```

Install Python dependencies:

```
pip install r requirements.txt
```

### Frontend Setup

Navigate to the frontend directory:

```
cd frontend
```

Install Node.js dependencies:

```
npm install
```

## Running the Application

### Start the Backend Server

From the backend directory, start the FastAPI server:

```
uvicorn main:app reload
```

The backend API will be available at `http://localhost:8000`. You can access the interactive API documentation at `http://localhost:8000/docs`.

### Start the Frontend Application

From the frontend directory, start the React development server:

```
npm start
```

The frontend application will automatically open in your browser at `http://localhost:3000`. If it does not open automatically, navigate to that URL manually.

## How It Works

### Pipeline Construction

Users begin by selecting nodes from the node palette, which can be accessed via the toolbar or collapsible sidebar in full screen mode. Each node type serves a specific purpose in the data processing workflow. Nodes are dragged onto the canvas and can be positioned anywhere within the workspace.

### Node Connections

Once nodes are placed on the canvas, users can connect them by dragging from output handles to input handles. The system supports multiple connections per node, allowing complex branching and merging of data flows. Connections are visually represented as animated edges between nodes.

### Pipeline Submission

When the pipeline design is complete, users click the Submit Pipeline button. The frontend collects all node and edge information, including node IDs, types, positions, and connection details. This data is formatted as JSON and sent to the backend API endpoint at `/pipelines/parse`.

### Backend Validation

The backend receives the pipeline configuration and performs several validation steps:

1. **Structure Validation**: Verifies that all nodes and edges are properly formatted
2. **Graph Construction**: Builds an adjacency list representation of the pipeline
3. **DAG Verification**: Uses Kahn's algorithm to perform topological sorting and detect cycles
4. **Response Generation**: Returns a summary including the number of nodes, number of edges, and whether the pipeline forms a valid DAG

### Response Handling

The frontend receives the validation response and displays it in a modal dialog. The results show:
- Total number of nodes in the pipeline
- Total number of edges connecting nodes
- DAG validation status (valid or invalid)

If the pipeline contains cycles, the DAG status will be false, indicating that the workflow cannot be executed in a linear fashion.

## API Endpoints

### GET /

Health check endpoint that returns a simple ping pong response.

**Response**: `{"Ping": "Pong"}`

### POST /pipelines/parse

Validates a pipeline configuration and checks for DAG validity.

**Request Body**:
```json
{
  "nodes": [
    {
      "id": "string",
      "type": "string",
      "position": {"x": 0, "y": 0},
      "data": {}
    }
  ],
  "edges": [
    {
      "id": "string",
      "source": "string",
      "target": "string",
      "sourceHandle": "string",
      "targetHandle": "string"
    }
  ]
}
```

**Response**:
```json
{
  "num_nodes": 0,
  "num_edges": 0,
  "is_dag": true
}
```

## Technology Stack

**Frontend**
- React 18.2.0
- ReactFlow 11.8.3
- Zustand 4.4.1
- React Scripts 5.0.1

**Backend**
- FastAPI 0.117.1
- Uvicorn 0.35.0
- Pydantic 2.11.7

## Development

### Frontend Development

The frontend uses Create React App with hot module replacement enabled. Changes to source files will automatically reload in the browser. The application includes ESLint configuration for code quality.

### Backend Development

The backend uses Uvicorn with auto reload enabled. Changes to Python files will automatically restart the server. The FastAPI framework provides automatic API documentation at `/docs` endpoint.

## Project Structure

```
VectorShift Task/
├── backend/
│   ├── main.py              # FastAPI application and DAG validation logic
│   └── requirements.txt     # Python dependencies
├── frontend/
│   ├── public/              # Static assets
│   ├── src/
│   │   ├── components/      # Reusable React components
│   │   ├── nodes/           # Node type implementations
│   │   ├── styles/          # Theme and styling configuration
│   │   ├── App.js           # Main application component
│   │   ├── ui.js            # Pipeline UI component
│   │   ├── toolbar.js       # Node palette toolbar
│   │   ├── submit.js        # Pipeline submission logic
│   │   └── store.js         # Zustand state management
│   └── package.json         # Node.js dependencies
└── README.md                # This file
```

## Troubleshooting

**Backend Connection Issues**: Ensure the backend server is running on port 8000 before starting the frontend. If you need to change the backend URL, set the `REACT_APP_API_URL` environment variable in the frontend.

**Port Conflicts**: If port 3000 or 8000 are already in use, you may need to stop other applications or configure different ports.

**Python Virtual Environment**: Always activate your virtual environment before running the backend server to ensure correct dependency versions.

**Node Module Issues**: If you encounter dependency issues in the frontend, try deleting `node_modules` and `package lock.json`, then run `npm install` again.

## License

This project is a technical assessment and is provided as is for evaluation purposes.

