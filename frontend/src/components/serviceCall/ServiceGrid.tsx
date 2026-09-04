
import { DataGrid, type GridColDef } from '@mui/x-data-grid'
import { useEffect, useState } from 'react'
import apiClient from '../../api/client'
import { Alert, Box } from '@mui/material'
import { updateRow } from '../../api/persist'
import { isAdmin, isTechnician } from '../../context/roles'


function ServiceGrid() {

    const columns: GridColDef[] = [
        { field: "id", headerName: "ID", flex: 1, type: "number" },
        { field: "title", headerName: "Title", flex: 2, type: "string", editable: isAdmin() },
        { field: "atm_id", headerName: "ATM ID", flex: 1, type: "number", editable: isAdmin() },
        { field: "technician_id", headerName: "Technician ID", flex: 1, type: "number", editable: isAdmin() },
        {
            field: "priority", headerName: "Priority", flex: 2, type: "singleSelect", editable: isAdmin(),
            valueOptions: ["Low", "Medium", "Critical"]
        },
        {
            field: "status", headerName: "Status", flex: 2, type: "singleSelect", editable: (isAdmin()||isTechnician()),
            valueOptions: ["Pending", "In-Progress", "Completed", "Failed"]
        },
    ]

    const [serviceCalls, setServiceCalls] = useState([])
    const [loading, setLoading] = useState(true)
    const [error, setError] = useState<any>(null)

    useEffect(() => {
        async function fetchData() {
            setLoading(true)
            setError(null)
            try {
                const response = await apiClient.get("/service-calls")
                setServiceCalls(response.data)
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

    async function updateStatus(endpoint:string,newRow: any) {
        await apiClient.patch(`${endpoint}/${newRow.id}/status`, newRow)
        return newRow
    }
    const updateGrid = isTechnician() ? updateStatus : updateRow

    if (error) {
        return <Alert severity="error">{error}</Alert>
    }

    return <>
        <Box sx={{ width: "100%" }}>
            <DataGrid
                label="Service Calls" showToolbar
                rows={serviceCalls} columns={columns}
                getRowId={(row) => row.id}
                editMode="row"
                processRowUpdate={(newRow) => updateGrid("/service-calls", newRow)}
                onProcessRowUpdateError={(error) => console.log(error)}
                loading={loading}
            />
        </Box>
    </>
}

export default ServiceGrid