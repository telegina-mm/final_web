import { Link, useNavigate } from 'react-router-dom'
import { useAuth } from '../contexts/AuthContext'
import './Layout.css'

interface LayoutProps {
  children: React.ReactNode
}

export default function Layout({ children }: LayoutProps) {
  const { user, logout } = useAuth()
  const navigate = useNavigate()

  const handleLogout = () => {
    logout()
    navigate('/login')
  }

  return (
    <div className="layout">
      <header className="header">
        <div className="container">
          <div className="header-content">
            <Link to="/" className="logo">
              Blog Platform
            </Link>
            <nav className="nav">
              <Link to="/">Главная</Link>
              <Link to="/search">Поиск</Link>
              <Link to="/admin">Админ-панель</Link>
              {user ? (
                <>
                  <Link to="/create">Создать пост</Link>
                  <Link to="/profile">Профиль</Link>
                  <span className="username">
                    {user.username}
                    {user.role === 'admin' && <span className="role-badge admin-badge">ADMIN</span>}
                    {user.role === 'user' && <span className="role-badge user-badge">USER</span>}
                  </span>
                  <button onClick={handleLogout} className="btn btn-secondary">
                    Выйти
                  </button>
                </>
              ) : (
                <>
                  <Link to="/login">Войти</Link>
                  <Link to="/register">Регистрация</Link>
                </>
              )}
            </nav>
          </div>
        </div>
      </header>
      <main className="main">
        <div className="container">{children}</div>
      </main>
      <footer className="footer">
        <div className="container">
          <p>&copy; 2024 Blog Platform. All rights reserved.</p>
        </div>
      </footer>
    </div>
  )
}

