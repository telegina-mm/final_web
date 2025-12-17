import { describe, it, expect, vi } from 'vitest'
import { render, screen, fireEvent, waitFor } from '@testing-library/react'
import { BrowserRouter } from 'react-router-dom'
import Login from '../Login'
import { AuthProvider } from '../../contexts/AuthContext'

vi.mock('../../api/auth', () => ({
  authApi: {
    login: vi.fn(),
  },
}))

describe('Login', () => {
  it('renders login form', () => {
    render(
      <BrowserRouter>
        <AuthProvider>
          <Login />
        </AuthProvider>
      </BrowserRouter>
    )

    expect(screen.getByLabelText('Имя пользователя')).toBeInTheDocument()
    expect(screen.getByLabelText('Пароль')).toBeInTheDocument()
    expect(screen.getByRole('button', { name: /войти/i })).toBeInTheDocument()
  })

  it('validates form fields', async () => {
    render(
      <BrowserRouter>
        <AuthProvider>
          <Login />
        </AuthProvider>
      </BrowserRouter>
    )

    const submitButton = screen.getByRole('button', { name: /войти/i })
    fireEvent.click(submitButton)

    await waitFor(() => {
      expect(screen.getByLabelText('Имя пользователя')).toBeInvalid()
      expect(screen.getByLabelText('Пароль')).toBeInvalid()
    })
  })
})

