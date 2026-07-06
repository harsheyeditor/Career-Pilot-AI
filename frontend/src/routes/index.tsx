import { createBrowserRouter, Navigate } from 'react-router-dom';
import { NotFoundPage } from '../pages/NotFoundPage';
import { AppLayout } from '../layouts/AppLayout';
import { LandingPage } from '../pages/LandingPage';
import DashboardPage from '../pages/dashboard/DashboardPage';
import { ProfileWizardPage } from '../pages/wizard/ProfileWizardPage';
import ReportsPage from '../pages/dashboard/ReportsPage';
import CompareRolesPage from '../pages/dashboard/CompareRolesPage';
import AdminDashboard from '../pages/AdminDashboard';

export const router = createBrowserRouter([
  {
    path: '/',
    element: <LandingPage />,
  },
  {
    path: '/admin',
    element: <AdminDashboard />,
  },
  {
    path: '/wizard',
    element: <ProfileWizardPage />,
  },
  {
    element: <AppLayout />,
    children: [
      {
        path: '/dashboard',
        element: <DashboardPage />,
      },
      {
        path: '/reports',
        element: <ReportsPage />,
      },
      {
        path: '/reports/:id',
        element: <ReportsPage />,
      },
      {
        path: '/compare',
        element: <CompareRolesPage />,
      },
      // Profile, roadmap etc. to be added in future sprints
      {
        path: '/profile',
        element: <Navigate to="/wizard" replace />,
      },
    ],
  },
  {
    path: '*',
    element: <NotFoundPage />,
  },
]);
