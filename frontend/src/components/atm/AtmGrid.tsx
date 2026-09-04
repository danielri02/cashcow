import { useEffect, useState } from "react"
import apiClient from "../../api/client"
import { DataGrid, type GridColDef } from "@mui/x-data-grid"
import { Alert, Box } from "@mui/material"
import { updateRow } from "../../api/persist"
import { isAdmin } from "../../context/roles"

function AtmGrid() {

    const columns: GridColDef[] = [
        {
            field: "id", headerName: "ID", flex: 1, type: "number",
            //renderCell: (params) => (<Link to={`/atms/${params.row.id}`}>{params.value}</Link>)
        },
        { field: "branch_id", headerName: "Branch ID", flex: 1, type: "number", editable: isAdmin() },
        { field: "serial_number", headerName: "Serial Number", flex: 2, type: "string", editable: isAdmin() },
        { field: "model", headerName: "Model", flex: 1, type: "string", editable: isAdmin() },
        { field: "cash_level", headerName: "Cash Level", flex: 2, type: "number", valueFormatter: (value) => `${value}%`, editable: isAdmin() },
        {
            field: "status", headerName: "Status", flex: 2, type: "singleSelect", editable: isAdmin(),
            valueOptions: ["Operational", "Maintenance", "Low-Cash", "Offline"]
        },
    ]

    const [atms, setAtms] = useState([])
    const [loading, setLoading] = useState(true)
    const [error, setError] = useState<any>(null)


    useEffect(() => {
        async function fetchData() {
            setLoading(true)
            setError(null)
            try {
                const response = await apiClient.get("/atms")
                setAtms(response.data)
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
                label="ATMs" showToolbar
                rows={atms} columns={columns}
                getRowId={(row) => row.id}
                editMode="row"
                processRowUpdate={(newRow) => updateRow("/atms", newRow)}
                onProcessRowUpdateError={(error) => console.log(error)}
                loading={loading}
            />
        </Box>
    </>
}

export default AtmGrid