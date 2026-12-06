+++
title = "SetIgnoreNote"
api_version = "101051"
category = "General"
+++

# SetIgnoreNote

Updates the note associated with a specific ignored entry in the player's ignore list.

## Signature

```lua
SetIgnoreNote(luaindex ignoreIndex, string note)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| ignoreIndex | luaindex | The index of the ignored entry in the player's ignore list. |
| note | string | The new note text to assign to the ignored entry. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local function noteEditedFunction(displayName, newNote)
    for i = 1, GetNumIgnored() do
        local curDisplayName, note = GetIgnoredInfo(i)
        if displayName == curDisplayName then
            SetIgnoreNote(i, newNote)
            break
        end
    end
end
