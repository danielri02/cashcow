
import { DataGrid, type GridColDef } from '@mui/x-data-grid'
import { useEffect, useState } from 'react'
import apiClient from '../../api/client'
import { Alert, Box } from '@mui/material'
import { updateRow } from '../../api/persist'
import { isAdmin } from '../../context/roles'



function BranchGrid() {

    const columns: GridColDef[] = [
        { field: "id", headerName: "ID", flex: 1, type: "number" },
        { field: "name", headerName: "Name", flex: 2, type: "string", editable: isAdmin() },
        { field: "region", headerName: "Region", flex: 1, type: "string", editable: isAdmin() },
        { field: "capacity", headerName: "Capacity", flex: 1, type: "number", editable: isAdmin() },
        { field: "supervisor_id", headerName: "Supervisor ID", flex: 1, type: "number", editable: isAdmin() },
    ]

    const [branches, setBranches] = useState([])
    const [loading, setLoading] = useState(true)
    const [error, setError] = useState<any>(null)

    useEffect(() => {
        async function fetchData() {
            setLoading(true)
            setError(null)
            try {
                const response = await apiClient.get("/branches")
                setBranches(response.data)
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

    if (error) {
        return <Alert severity="error">{error}</Alert>
    }

    return <>
        <Box sx={{ width: "100%" }}>
            <DataGrid
                label="Branches" showToolbar
                rows={branches} columns={columns}
                getRowId={(row) => row.id}
                editMode="row"
                processRowUpdate={(newRow) => updateRow("/branches", newRow)}
                onProcessRowUpdateError={(error) => console.log(error)}
                loading={loading}
            />
        </Box>
    </>
}

export default BranchGrid