import api from './client'

export interface Rating {
  id: number
  userId: number
  postId: number
  value: number
  createdAt: string
}

export interface RatingCreate {
  postId: number
  value: number
}

export const ratingsApi = {
  create: async (data: RatingCreate): Promise<Rating> => {
    const response = await api.post<Rating>('/ratings', data)
    return response.data
  },
  delete: async (postId: number): Promise<void> => {
    await api.delete(`/ratings/post/${postId}`)
  },
}

