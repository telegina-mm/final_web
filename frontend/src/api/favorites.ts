import api from './client'

export interface Favorite {
  id: number
  userId: number
  postId: number
  createdAt: string
}

export const favoritesApi = {
  getAll: async (params?: { skip?: number; limit?: number }): Promise<Favorite[]> => {
    const response = await api.get<Favorite[]>('/favorites', { params })
    return response.data
  },
  add: async (postId: number): Promise<Favorite> => {
    const response = await api.post<Favorite>(`/favorites/post/${postId}`)
    return response.data
  },
  remove: async (postId: number): Promise<void> => {
    await api.delete(`/favorites/post/${postId}`)
  },
  check: async (postId: number): Promise<{ isFavorite: boolean }> => {
    const response = await api.get<{ isFavorite: boolean }>(`/favorites/post/${postId}/check`)
    return response.data
  },
}

