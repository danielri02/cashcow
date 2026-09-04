
import { DataGrid, type GridColDef } from '@mui/x-data-grid'
import { useEffect, useState } from 'react'
import apiClient from '../../api/client'
import { Alert, Box, Link } from '@mui/material'
import { updateRow } from '../../api/persist'
import { isAdmin } from '../../context/roles'


function ReportGrid() {

    const columns: GridColDef[] = [
        { field: "id", headerName: "ID", flex: 1, type: "number" },
        { field: "service_id", headerName: "Service Call ID", flex: 1, type: "number", editable: isAdmin() },
        { field: "timestamp", headerName: "Timestamp", flex: 2, type: "dateTime", valueGetter: (value) => new Date(value) },
        { field: "notes", headerName: "Notes", flex: 2, type: "string", editable: isAdmin() },
        {
            field: "file_url", headerName: "File URL", flex: 2, type: "string", editable: false,
            renderCell: (params) => (
                <Link href={params.value} target="_blank" rel="noopener noreferrer">{params.value}</Link>
            )
        },
    ]

    const [reports, setReports] = useState([])
    const [loading, setLoading] = useState(true)
    const [error, setError] = useState<any>(null)

    useEffect(() => {
        async function fetchData() {
            setLoading(true)
            setError(null)
            try {
                const response = await apiClient.get("/diagnostic-reports")
                setReports(response.data)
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
                label="Diagnostic Reports" showToolbar
                rows={reports} columns={columns}
                getRowId={(row) => row.id}
                editMode="row"
                processRowUpdate={(newRow) => updateRow("/diagnostic-reports", newRow)}
                onProcessRowUpdateError={(error) => console.log(error)}
                loading={loading}
            />
        </Box>
    </>
}

export default ReportGrid