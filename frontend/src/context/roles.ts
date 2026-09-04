import { useAuth } from "./AuthContext";


export function isAdmin() {
    const { user } = useAuth()
    return user.role == "AdminRole"
}

export function isTechnician() {
    const { user } = useAuth()
    return user.role == "TechnicianRole"
}

export function isAuditor() {
    const { user } = useAuth()
    return user.role == "AuditorRole"
}