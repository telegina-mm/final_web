import { useState } from 'react'
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query'
import { Link } from 'react-router-dom'
import { useAuth } from '../contexts/AuthContext'
import { usersApi } from '../api/users'
import { favoritesApi } from '../api/favorites'
import './Profile.css'

export default function Profile() {
  const { user } = useAuth()
  const queryClient = useQueryClient()
  const [username, setUsername] = useState(user?.username || '')
  const [email, setEmail] = useState(user?.email || '')
  const [password, setPassword] = useState('')
  const [error, setError] = useState('')
  const [success, setSuccess] = useState('')

  const updateMutation = useMutation({
    mutationFn: (data: { username?: string; email?: string; password?: string }) =>
      usersApi.update(user!.id, data),
    onSuccess: () => {
      setSuccess('Профиль обновлен')
      setPassword('')
      queryClient.invalidateQueries({ queryKey: ['user'] })
    },
    onError: (err: any) => {
      setError(err.response?.data?.detail || 'Ошибка обновления профиля')
    },
  })

  const { data: favorites } = useQuery({
    queryKey: ['favorites'],
    queryFn: () => favoritesApi.getAll(),
    enabled: !!user,
  })

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault()
    setError('')
    setSuccess('')

    if (username.length < 3) {
      setError('Имя пользователя должно быть не менее 3 символов')
      return
    }

    const updateData: { username?: string; email?: string; password?: string } = {}
    if (username !== user?.username) updateData.username = username
    if (email !== user?.email) updateData.email = email
    if (password) {
      if (password.length < 6) {
        setError('Пароль должен быть не менее 6 символов')
        return
      }
      updateData.password = password
    }

    if (Object.keys(updateData).length === 0) {
      setError('Нет изменений для сохранения')
      return
    }

    updateMutation.mutate(updateData)
  }

  return (
    <div className="profile">
      <h1>Профиль</h1>
      <div className="profile-content">
        <div className="profile-form">
          <h2>Редактировать профиль</h2>
          {error && <div className="error">{error}</div>}
          {success && <div className="success">{success}</div>}
          <form onSubmit={handleSubmit}>
            <div className="form-group">
              <label>Имя пользователя</label>
              <input
                type="text"
                value={username}
                onChange={(e) => setUsername(e.target.value)}
                required
                minLength={3}
                maxLength={50}
              />
            </div>
            <div className="form-group">
              <label>Email</label>
              <input
                type="email"
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                required
              />
            </div>
            <div className="form-group">
              <label>Новый пароль (оставьте пустым, чтобы не менять)</label>
              <input
                type="password"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                minLength={6}
              />
            </div>
            <button type="submit" className="btn btn-primary" disabled={updateMutation.isPending}>
              {updateMutation.isPending ? 'Сохранение...' : 'Сохранить'}
            </button>
          </form>
        </div>
        <div className="favorites-section">
          <h2>Избранное</h2>
          {favorites && favorites.length === 0 ? (
            <p>Нет избранных постов</p>
          ) : (
            <ul>
              {favorites?.map((fav) => (
                <li key={fav.id}>
                  <Link to={`/post/${fav.postId}`}>Пост #{fav.postId}</Link>
                </li>
              ))}
            </ul>
          )}
        </div>
      </div>
    </div>
  )
}

