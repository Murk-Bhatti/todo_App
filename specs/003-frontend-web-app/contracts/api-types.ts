/**
 * Frontend API Types
 *
 * Type definitions for the Todo Backend API.
 * These types mirror the backend OpenAPI schema from 002-backend-api.
 *
 * @see specs/002-backend-api/contracts/openapi.yaml
 */

// ============================================================================
// Task Types
// ============================================================================

/**
 * Task entity as returned by the API.
 * Maps to TaskResponse schema in OpenAPI spec.
 */
export interface Task {
  /** Unique task identifier (UUID) */
  id: string;
  /** Owner's user ID (UUID) */
  user_id: string;
  /** Task title (1-200 characters) */
  title: string;
  /** Task description (optional, max 2000 characters) */
  description: string | null;
  /** Whether the task is completed */
  is_completed: boolean;
  /** ISO 8601 timestamp when task was created */
  created_at: string;
}

/**
 * Request body for creating a new task.
 * Maps to TaskCreate schema in OpenAPI spec.
 */
export interface TaskCreate {
  /** Task title (required, 1-200 characters) */
  title: string;
  /** Task description (optional, max 2000 characters) */
  description?: string;
}

/**
 * Request body for updating an existing task.
 * Maps to TaskUpdate schema in OpenAPI spec.
 * All fields are optional (partial update).
 */
export interface TaskUpdate {
  /** New task title (optional, 1-200 characters) */
  title?: string;
  /** New task description (optional, max 2000 characters) */
  description?: string;
}

/**
 * Response from listing tasks.
 * Maps to TaskListResponse schema in OpenAPI spec.
 */
export interface TaskListResponse {
  /** Array of tasks */
  tasks: Task[];
  /** Total count of tasks */
  count: number;
}

// ============================================================================
// Error Types
// ============================================================================

/**
 * Standard error response from API.
 * Maps to ErrorResponse schema in OpenAPI spec.
 */
export interface ApiErrorResponse {
  error: {
    /** Error code (e.g., "VALIDATION_ERROR", "UNAUTHORIZED") */
    code: string;
    /** Human-readable error message */
    message: string;
    /** Additional error details (optional) */
    details?: Record<string, unknown>;
  };
}

/**
 * Known error codes from the API.
 */
export type ApiErrorCode =
  | "VALIDATION_ERROR"
  | "UNAUTHORIZED"
  | "FORBIDDEN"
  | "NOT_FOUND"
  | "INTERNAL_ERROR";

// ============================================================================
// Health Check Types
// ============================================================================

/**
 * Response from health check endpoint.
 */
export interface HealthCheckResponse {
  /** Service status */
  status: "healthy" | "unhealthy";
  /** Database connection status */
  database: "connected" | "disconnected";
}

// ============================================================================
// API Client Types
// ============================================================================

/**
 * API client configuration.
 */
export interface ApiClientConfig {
  /** Base URL for API requests (e.g., "http://localhost:8000") */
  baseUrl: string;
  /** Function to get the current auth token */
  getToken: () => string | null;
  /** Optional request timeout in milliseconds */
  timeout?: number;
}

/**
 * Generic API response wrapper.
 */
export interface ApiResponse<T> {
  data: T;
  status: number;
}

/**
 * API request options.
 */
export interface ApiRequestOptions {
  /** HTTP method */
  method: "GET" | "POST" | "PUT" | "PATCH" | "DELETE";
  /** Request body (for POST/PUT/PATCH) */
  body?: unknown;
  /** Additional headers */
  headers?: Record<string, string>;
  /** Override auth requirement (default: true) */
  requireAuth?: boolean;
}

// ============================================================================
// Endpoint Definitions
// ============================================================================

/**
 * API endpoints with their expected request/response types.
 * Used for type-safe API client implementation.
 */
export interface ApiEndpoints {
  tasks: {
    /** GET /api/users/{userId}/todos */
    list: (userId: string) => Promise<TaskListResponse>;
    /** POST /api/users/{userId}/todos */
    create: (userId: string, data: TaskCreate) => Promise<Task>;
    /** GET /api/users/{userId}/todos/{taskId} */
    get: (userId: string, taskId: string) => Promise<Task>;
    /** PUT /api/users/{userId}/todos/{taskId} */
    update: (userId: string, taskId: string, data: TaskUpdate) => Promise<Task>;
    /** PATCH /api/users/{userId}/todos/{taskId} */
    toggle: (userId: string, taskId: string) => Promise<Task>;
    /** DELETE /api/users/{userId}/todos/{taskId} */
    delete: (userId: string, taskId: string) => Promise<void>;
  };
  health: {
    /** GET /api/health */
    check: () => Promise<HealthCheckResponse>;
  };
}
