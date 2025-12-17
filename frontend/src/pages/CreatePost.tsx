import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { useMutation } from '@tanstack/react-query'
import { postsApi } from '../api/posts'
import './CreatePost.css'

export default function CreatePost() {
  const [title, setTitle] = useState('')
  const [content, setContent] = useState('')
  const [error, setError] = useState('')
  const navigate = useNavigate()

  const createMutation = useMutation({
    mutationFn: postsApi.create,
    onSuccess: (post) => {
      navigate(`/post/${post.id}`)
    },
    onError: (err: any) => {
      setError(err.response?.data?.detail || 'Ошибка создания поста')
    },
  })

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault()
    setError('')

    if (title.length < 1 || title.length > 200) {
      setError('Заголовок должен быть от 1 до 200 символов')
      return
    }

    if (content.length < 10) {
      setError('Содержание должно быть не менее 10 символов')
      return
    }

    createMutation.mutate({ title, content })
  }

  return (
    <div className="create-post">
      <h1>Создать пост</h1>
      {error && <div className="error">{error}</div>}
      <form onSubmit={handleSubmit}>
        <div className="form-group">
          <label>Заголовок</label>
          <input
            type="text"
            value={title}
            onChange={(e) => setTitle(e.target.value)}
            required
            minLength={1}
            maxLength={200}
          />
        </div>
        <div className="form-group">
          <label>Содержание</label>
          <textarea
            value={content}
            onChange={(e) => setContent(e.target.value)}
            required
            minLength={10}
          />
        </div>
        <button type="submit" className="btn btn-primary" disabled={createMutation.isPending}>
          {createMutation.isPending ? 'Создание...' : 'Создать пост'}
        </button>
      </form>
    </div>
  )
}

