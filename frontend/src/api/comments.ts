import api from './client'

export interface Comment {
  id: number
  content: string
  authorId: number
  postId: number
  parentCommentId: number | null
  createdAt: string
  updatedAt: string
}

export interface CommentCreate {
  content: string
  postId: number
  parentCommentId?: number | null
}

export const commentsApi = {
  getByPost: async (postId: number, params?: { skip?: number; limit?: number }): Promise<Comment[]> => {
    const response = await api.get<Comment[]>(`/comments/post/${postId}`, { params })
    return response.data
  },
  create: async (data: CommentCreate): Promise<Comment> => {
    const response = await api.post<Comment>('/comments', data)
    return response.data
  },
  update: async (id: number, content: string): Promise<Comment> => {
    const response = await api.put<Comment>(`/comments/${id}`, { content })
    return response.data
  },
  delete: async (id: number): Promise<void> => {
    await api.delete(`/comments/${id}`)
  },
}

