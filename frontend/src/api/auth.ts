import api from './client'

export interface User {
  id: number
  username: string
  email: string
  role: string
  createdAt: string
}

export interface LoginData {
  username: string
  password: string
}

export interface RegisterData {
  username: string
  email: string
  password: string
}

export interface Token {
  access_token: string
  token_type: string
}

export const authApi = {
  login: async (data: LoginData): Promise<Token> => {
    const response = await api.post<Token>('/auth/login', data)
    return response.data
  },
  register: async (data: RegisterData): Promise<User> => {
    const response = await api.post<User>('/auth/register', data)
    return response.data
  },
}

