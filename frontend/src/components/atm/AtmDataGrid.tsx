import { useEffect, useState } from "react"
import apiClient from "../../api/client"
import { DataGrid, type GridColDef } from "@mui/x-data-grid"
import { Box } from "@mui/material"
import { Link } from "react-router"

const columns: GridColDef[] = [
    { field: "id", headerName: "ID", width: 50, type: "number",
        renderCell: (params) => (<Link to={`/atms/${params.row.id}`}>{params.value}</Link>)
    },
    { field: "serial_number", headerName: "Serial Number", width: 120, type: "string" },
]

function AtmDataGrid() {
    const [atms, setAtms] = useState([])
    const [loading, setLoading] = useState(true)
    const [error, setError] = useState<any>(null)

    useEffect(() => {
        async function fetchAtms() {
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
        fetchAtms()
    }, [])

    return <>
        <Box sx={{ height: 400, width: "100%" }}>
            <DataGrid rows={atms} columns={columns} getRowId={(row) => row.id} />
        </Box>
    </>
}

export default AtmDataGrid