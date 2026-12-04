import { apiClient } from './client';
import { isDemoMode } from './config';

export interface AuthCustomer {
  id: string;
  name: string;
  email?: string;
  phone: string;
  created_at: string;
}

export interface RegisterRequest {
  name: string;
  email?: string;
  phone: string;
  password: string;
}

export interface LoginRequest {
  identifier: string;
  password: string;
}

export interface DeletionRequestResponse {
  request_id: string;
  status: string;
  submitted_at: string;
}

export const authApi = {
  register(payload: RegisterRequest): Promise<AuthCustomer> {
    return apiClient.post<AuthCustomer>('/auth/register', payload);
  },

  login(payload: LoginRequest): Promise<AuthCustomer> {
    return apiClient.post<AuthCustomer>('/auth/login', payload);
  },

  logout(): Promise<void> {
    if (isDemoMode()) {
      return Promise.resolve();
    }
    return apiClient.post<void>('/auth/logout');
  },

  getMe(): Promise<AuthCustomer> {
    return apiClient.get<AuthCustomer>('/me');
  },

  updateMe(payload: { name?: string; email?: string; phone?: string }): Promise<AuthCustomer> {
    return apiClient.patch<AuthCustomer>('/me', payload);
  },

  requestDeletion(): Promise<DeletionRequestResponse> {
    return apiClient.post<DeletionRequestResponse>('/me/deletion-requests');
  },
};
