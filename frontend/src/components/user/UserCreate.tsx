

import { DataGrid, type GridColDef, type GridRowSelectionModel } from '@mui/x-data-grid'
import { Box, Button, Stack } from '@mui/material'
import { Add } from '@mui/icons-material'
import { createRows } from '../../api/persist'
import { useState } from 'react'

const columns: GridColDef[] = [
    { field: "username", headerName: "Username", flex: 2, type: "string", editable: true },
    { field: "password", headerName: "Password", flex: 2, type: "string", editable: true },
    {
        field: "role", headerName: "Role", flex: 1, type: "singleSelect", editable: true,
            valueOptions: ["AdminRole", "TechnicianRole", "AuditorRole"]
     },
]

function UserCreate() {
    const [loading, setLoading] = useState(false)
    const [rows, setRows] = useState<any>([])
    const [selection, setSelection] = useState<GridRowSelectionModel>({
        type: "include",
        ids: new Set(),
    })

    function addRow() {
        if (rows.length < 1) {
            const row_id = Date.now()
            setRows((rows: any) => [
                ...rows,
                { row_id, username: "", password: "", role: "" }
            ])
        }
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
            await createRows("/auth/register", rows)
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
                        New User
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
                        label="Create Users" showToolbar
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

export default UserCreate