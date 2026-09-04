
import { DataGrid, type GridColDef } from '@mui/x-data-grid'
import { useEffect, useState } from 'react'
import apiClient from '../../api/client'
import { Alert, Box, CircularProgress } from '@mui/material'

const columns: GridColDef[] = [
    { field: "service_call_id", headerName: "Service Call ID", flex: 1, type: "number" },
    { field: "atm_branch_id", headerName: "ATM Branch ID", flex: 1, type: "number" },
    { field: "technician_branch_id", headerName: "Technician Branch ID", flex: 1, type: "number" },
    { field: "service_priority", headerName: "Priority", flex: 1, type: "string" },
    { field: "service_status", headerName: "Status", flex: 1, type: "string" },
]

function ColocationDiscrepancies() {
    const [discrepancies, setDiscrepancies] = useState([])
    const [loading, setLoading] = useState(true)
    const [error, setError] = useState<any>(null)

    useEffect(() => {
        async function fetchData() {
            setLoading(true)
            setError(null)
            try {
                const response = await apiClient.get("/service-calls/colocation-discrepancies")
                setDiscrepancies(response.data)
            }
            catch (error) {
                setError(error)
            }
            finally {
                setLoading(false)
            }
        }
        fetchData()
    }, [])

    if (loading) {
        return <CircularProgress />
    }
    if (error) {
        return <Alert severity="error">{error}</Alert>
    }

    return <>
        <Box sx={{ width: "100%" }}>
            <DataGrid label="Colocation Discrepancies" rows={discrepancies} columns={columns} getRowId={(row) => row.service_call_id} showToolbar />
        </Box>
    </>
}

export default ColocationDiscrepancies