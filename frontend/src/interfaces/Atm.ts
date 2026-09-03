


type AtmStatus = "Operational" | "Low-Cash" | "Maintenance" | "Offline"

export interface Atm {
    id?: number
    serial_number?: string
    model?: string
    cash_level?: number
    status?: AtmStatus
    branch_id?: number
}

export const atmStatusValues: AtmStatus[] = ["Operational", "Low-Cash", "Maintenance", "Offline"]
