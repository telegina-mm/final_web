import api from './client'

export interface AdminUser {
  id: number
  username: string
  email: string
  password: string
  role: string
  created_at: string | null
  updated_at: string | null
}

export interface AdminPost {
  id: number
  author_id: number
  title: string
  content: string
  created_at: string | null
  updated_at: string | null
}

export interface AdminComment {
  id: number
  post_id: number
  author_id: number
  content: string
  created_at: string | null
  updated_at: string | null
}

export interface AdminRating {
  id: number
  user_id: number
  post_id: number
  value: number
  created_at: string | null
}

export interface AdminFavorite {
  id: number
  user_id: number
  post_id: number
  created_at: string | null
}

export interface AdminStats {
  users: number
  posts: number
  comments: number
  ratings: number
  favorites: number
}

export const adminApi = {
  getUsers: async (): Promise<AdminUser[]> => {
    const response = await api.get<AdminUser[]>('/admin/users')
    return response.data
  },
  getPosts: async (): Promise<AdminPost[]> => {
    const response = await api.get<AdminPost[]>('/admin/posts')
    return response.data
  },
  getComments: async (): Promise<AdminComment[]> => {
    const response = await api.get<AdminComment[]>('/admin/comments')
    return response.data
  },
  getRatings: async (): Promise<AdminRating[]> => {
    const response = await api.get<AdminRating[]>('/admin/ratings')
    return response.data
  },
  getFavorites: async (): Promise<AdminFavorite[]> => {
    const response = await api.get<AdminFavorite[]>('/admin/favorites')
    return response.data
  },
  getStats: async (): Promise<AdminStats> => {
    const response = await api.get<AdminStats>('/admin/stats')
    return response.data
  },
}

