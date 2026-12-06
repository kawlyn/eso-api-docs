+++
title = "GetSelectedLFGRole"
api_version = "101051"
category = "General"
+++

# GetSelectedLFGRole

Returns the currently selected role for the Group Finder.

## Signature

```lua
GetSelectedLFGRole()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| role | LFGRole | The currently selected role for the Group Finder. |

## Example

```lua
local selectedRole = GetSelectedLFGRole()
if selectedRole == LFG_ROLE_DPS then
    -- Handle DPS selection
end
