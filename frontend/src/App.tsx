
import { BrowserRouter, Route, Routes } from 'react-router'
import Dashboard from './components/layout/Dashboard'
import AppLayout from './components/layout/AppLayout'
import AtmGrid from './components/atm/AtmGrid'
import BranchGrid from './components/branch/BranchGrid'
import TechnicianGrid from './components/technician/TechnicianGrid'
import ServiceGrid from './components/serviceCall/ServiceGrid'
import ReportGrid from './components/diagnosticReport/ReportGrid'
import LowCashAlerts from './components/atm/LowCashAlerts'
import ReliabilityRatios from './components/atm/ReliabilityRatios'
import MaintenanceFlags from './components/branch/MaintenanceFlags'
import ReportingLines from './components/technician/ReportingLines'
import ColocationDiscrepancies from './components/serviceCall/ColocationDiscrepancies'
import TechnicianCreate from './components/technician/TechnicianCreate'
import AtmCreate from './components/atm/AtmCreate'
import BranchCreate from './components/branch/BranchCreate'
import ServiceCreate from './components/serviceCall/ServiceCreate'
import LoginForm from './components/auth/LoginForm'
import RequireAuth from './components/auth/RequireAuth'
import { AuthProvider } from './context/AuthContext'
import UserGrid from './components/user/UserGrid'
import UserCreate from './components/user/UserCreate'
import ReportCreate from './components/diagnosticReport/ReportCreate'


function App() {
  return <>
    <AuthProvider>
      <BrowserRouter>
        <Routes>
          <Route path="/login" element={<LoginForm />} />
          <Route element={<RequireAuth />}>

            <Route element={<AppLayout />}>
              <Route path="/" element={<Dashboard />} />

              <Route path="/atms" element={<AtmGrid />} />
              <Route path="/atms/create" element={<AtmCreate />} />
              <Route path="/atms/low-cash-alerts" element={<LowCashAlerts />} />
              <Route path="/atms/reliability-ratios" element={<ReliabilityRatios />} />

              <Route path="/branches" element={<BranchGrid />} />
              <Route path="/branches/create" element={<BranchCreate />} />
              <Route path="/branches/maintenance-flags" element={<MaintenanceFlags />} />

              <Route path="/technicians" element={<TechnicianGrid />} />
              <Route path="/technicians/create" element={<TechnicianCreate />} />
              <Route path="/technicians/reporting-lines" element={<ReportingLines />} />

              <Route path="/service-calls" element={<ServiceGrid />} />
              <Route path="/service-calls/create" element={<ServiceCreate />} />
              <Route path="/service-calls/colocation-discrepancies" element={<ColocationDiscrepancies />} />

              <Route path="/diagnostic-reports" element={<ReportGrid />} />
              <Route path="/diagnostic-reports/create" element={<ReportCreate />} />

              <Route path="/users" element={<UserGrid />} />
              <Route path="/users/create" element={<UserCreate />} />

            </Route>
          </Route>
        </Routes>
      </BrowserRouter>
    </AuthProvider>
  </>
}

export default App
