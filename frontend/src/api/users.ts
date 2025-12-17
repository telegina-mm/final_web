import api from './client'
import { User } from './auth'

export interface UserUpdate {
  username?: string
  email?: string
  password?: string
}

export const usersApi = {
  getAll: async (params?: { skip?: number; limit?: number; search?: string }): Promise<User[]> => {
    const response = await api.get<User[]>('/users', { params })
    return response.data
  },
  getById: async (id: number): Promise<User> => {
    const response = await api.get<User>(`/users/${id}`)
    return response.data
  },
  update: async (id: number, data: UserUpdate): Promise<User> => {
    const response = await api.put<User>(`/users/${id}`, data)
    return response.data
  },
  delete: async (id: number): Promise<void> => {
    await api.delete(`/users/${id}`)
  },
}

