import { Box, FormControl, FormLabel, IconButton, MenuItem, Stack, TextField } from "@mui/material"
import { DateTimePicker } from "@mui/x-date-pickers"
import { Edit, Undo } from "@mui/icons-material"
import { useState } from "react"


interface Props {
    name: string
    dataType: "int" | "decimal" | "string" | "datetime" | "enum"
    label: string
    value: any
    savedValue: any
    enumValues?: string[]
    editable: boolean
    onChange: (name: string, value: any) => void
}

function DetailField({ name, label, dataType, value, savedValue, enumValues, editable, onChange }: Props) {
    const [editing, setEditing] = useState(false)

    function getField() {
        switch (dataType) {
            case "string":
                return <TextField value={value}></TextField>

            case "int":
                return <TextField type="number" value={value} onChange={e => onChange(name, parseInt(e.target.value))} />

            case "decimal":
                return <TextField type="number" value={value} onChange={e => onChange(name, parseFloat(e.target.value))} />

            case "enum":
                return (
                    <TextField select value={value} onChange={e => onChange(name, e.target.value)}>
                        {enumValues && enumValues.map(x =>
                            <MenuItem key={x} value={x}>{x}</MenuItem>
                        )}
                    </TextField>
                )

            case "datetime":
                return <DateTimePicker value={value} onChange={onChange} />
        }
    }

    return <>
        <FormControl>
            <FormLabel>{label}</FormLabel>
            <Stack direction="row" spacing={1}>
                <Box sx={{ width: 40, flexShrink: 0 }}>
                    {editing ?
                        <IconButton onClick={() => { onChange(name, savedValue); setEditing(false) }}>
                            <Undo />
                        </IconButton> :
                        <IconButton onClick={() => setEditing(true)}>
                            <Edit />
                        </IconButton>}
                </Box>
                <Box sx={{ width: { xs: "100%", sm: "50%", md: "35%" } }}>
                    {getField()}
                </Box>
            </Stack>
        </FormControl>
    </>
}

export default DetailField