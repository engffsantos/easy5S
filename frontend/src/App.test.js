import { render, screen } from '@testing-library/react';
import App from './App';
import { AuthProvider } from './context/AuthContext';

jest.mock('./services/api', () => ({
  __esModule: true,
  default: {
    get: jest.fn(),
    post: jest.fn(),
    put: jest.fn(),
    delete: jest.fn(),
  },
}));

test('renders login page for unauthenticated users', () => {
  localStorage.clear();

  render(
    <AuthProvider>
      <App />
    </AuthProvider>
  );

  expect(screen.getByRole('heading', { name: /login/i })).toBeInTheDocument();
});
