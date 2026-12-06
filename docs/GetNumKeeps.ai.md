+++
title = "GetNumKeeps"
api_version = "101051"
category = "General"
+++

# GetNumKeeps

Returns the total number of keeps in the game world.

## Signature

```lua
GetNumKeeps()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numKeeps | integer | The total number of keeps. |

## Example

```lua
local numKeeps = GetNumKeeps()
for i = 1, numKeeps do
    local keepId, bgContext = GetKeepKeysByIndex(i)
    -- Process keep
end
