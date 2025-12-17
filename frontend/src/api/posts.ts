import api from './client'

export interface Post {
  id: number
  authorId: number
  title: string
  content: string
  createdAt: string
  updatedAt: string
  averageRating: number | null
  ratingCount: number
  favoriteCount: number
  commentCount: number
}

export interface PostCreate {
  title: string
  content: string
}

export interface PostUpdate {
  title?: string
  content?: string
}

export const postsApi = {
  getAll: async (params?: {
    skip?: number
    limit?: number
    search?: string
    author_id?: number
  }): Promise<Post[]> => {
    const response = await api.get<Post[]>('/posts', { params })
    return response.data
  },
  getById: async (id: number): Promise<Post> => {
    const response = await api.get<Post>(`/posts/${id}`)
    return response.data
  },
  create: async (data: PostCreate): Promise<Post> => {
    const response = await api.post<Post>('/posts', data)
    return response.data
  },
  update: async (id: number, data: PostUpdate): Promise<Post> => {
    const response = await api.put<Post>(`/posts/${id}`, data)
    return response.data
  },
  delete: async (id: number): Promise<void> => {
    await api.delete(`/posts/${id}`)
  },
  search: async (q: string, params?: { skip?: number; limit?: number }): Promise<Post[]> => {
    const response = await api.get<Post[]>('/posts/search/fulltext', {
      params: { q, ...params },
    })
    return response.data
  },
}

