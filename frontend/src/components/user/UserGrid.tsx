

import { DataGrid, type GridColDef } from '@mui/x-data-grid'
import { useEffect, useState } from 'react'
import apiClient from '../../api/client'
import { Alert, Box } from '@mui/material'
import { updateRow } from '../../api/persist'
import { isAdmin } from '../../context/roles'


function UserGrid() {

    const columns: GridColDef[] = [
        { field: "id", headerName: "ID", flex: 1, type: "number" },
        { field: "username", headerName: "Username", flex: 2, type: "string", editable: isAdmin() },
        { field: "hashed_password", headerName: "Hashed Password", flex: 1, type: "number", editable: isAdmin() },
        { field: "role", headerName: "Role", flex: 1, type: "singleSelect", editable: isAdmin(),
            valueOptions: ["AdminRole", "TechnicianRole", "AuditorRole"]
        }
    ]

    const [users, setUsers] = useState([])
    const [loading, setLoading] = useState(true)
    const [error, setError] = useState<any>(null)

    useEffect(() => {
        async function fetchData() {
            setLoading(true)
            setError(null)
            try {
                const response = await apiClient.get("/auth/users")
                setUsers(response.data)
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
                label="Users" showToolbar
                rows={users} columns={columns}
                getRowId={(row) => row.id}
                editMode="row"
                processRowUpdate={(newRow) => updateRow("/auth/users", newRow)}
                onProcessRowUpdateError={(error) => console.log(error)}
                loading={loading}
            />
        </Box>
    </>
}

export default UserGrid