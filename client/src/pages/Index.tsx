import { useAuth } from '@/contexts/AuthContext';
import AppLayout from '@/components/AppLayout';
import { Outlet, Navigate } from 'react-router-dom';

function AppContent() {
  const { isLoggedIn } = useAuth();

  if (!isLoggedIn) {
    return <Navigate to="/login" replace />;
  }

  return (
    <AppLayout>
      <Outlet />
    </AppLayout>
  );
}

export default function Index() {
  return <AppContent />;
}
