

import { DataGrid, type GridColDef, type GridRowSelectionModel } from '@mui/x-data-grid'
import { Box, Button, Stack } from '@mui/material'
import { Add } from '@mui/icons-material'
import { createRows } from '../../api/persist'
import { useState } from 'react'


const columns: GridColDef[] = [
    { field: "title", headerName: "Title", flex: 2, type: "string",editable: true },
    { field: "atm_id", headerName: "ATM ID", flex: 1, type: "number",editable: true },
    { field: "technician_id", headerName: "Technician ID", flex: 1, type: "number",editable: true },
    { field: "priority", headerName: "Priority", flex: 2, type: "singleSelect", editable: true,
        valueOptions: ["Low", "Medium", "Critical"]
    },
    { field: "status", headerName: "Status", flex: 2, type: "singleSelect",editable: true,
        valueOptions: ["Pending", "In-Progress", "Completed", "Failed"]
    },
]

function ServiceCreate() {
    const [loading, setLoading] = useState(false)
    const [rows, setRows] = useState<any>([])
    const [selection, setSelection] = useState<GridRowSelectionModel>({
        type: "include",
        ids: new Set(),
    })

    function addRow() {
        const row_id = Date.now()
        setRows((rows: any) => [
            ...rows,
            { row_id, title: "", atm_id: 0, technician_id: 0, priority: "Low", status: "Pending" }
        ])
    }

    function updateRow(newRow: any) {
        setRows((prev: any[]) => prev.map(row => row.row_id == newRow.row_id ? newRow : row))
        return newRow
    }

    function removeRows() {
        setRows((prev: any[]) => prev.filter(row => !selection.ids.has(row.row_id)))
    }

    async function submit() {
        setLoading(true)
        try {
            await createRows("/service-calls", rows)
            setRows([])
        }
        catch (error) {
        }
        finally {
            setLoading(false)
        }
    }

    return <>
        <Box sx={{ width: "100%" }}>
            <Stack direction="column" spacing={1}>
                <Stack direction="row" spacing={1}>
                    <Button startIcon={<Add />} onClick={addRow}>
                        New Service Call
                    </Button>
                    <Button variant="contained" onClick={submit}>
                        Save All
                    </Button>
                    <Button variant="contained" onClick={removeRows}>
                        Remove Selected
                    </Button>
                </Stack>

                <Box sx={{ width: "100%" }}>
                    <DataGrid
                        label="Create Service Calls" showToolbar
                        rows={rows} columns={columns}
                        getRowId={(row) => row.row_id}
                        editMode="row"
                        processRowUpdate={(newRow) => updateRow(newRow)}
                        onProcessRowUpdateError={(error) => console.log(error)}
                        loading={loading}
                        checkboxSelection
                        rowSelectionModel={selection}
                        onRowSelectionModelChange={setSelection}
                        disableRowSelectionOnClick
                    />
                </Box>
            </Stack>
        </Box>
    </>
}

export default ServiceCreate