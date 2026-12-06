+++
title = "GetKeepKeysByIndex"
api_version = "101051"
category = "General"
+++

# GetKeepKeysByIndex

Retrieves the keep ID and battleground context for a specific keep index.

## Signature

```lua
GetKeepKeysByIndex(*luaindex* _index_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the keep. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | The ID of the keep. |
| battlegroundContext | integer | The battleground context associated with the keep. |

## Example

```lua
local numKeeps = GetNumKeeps()
for i = 1, numKeeps do
    local keepId, bgContext = GetKeepKeysByIndex(i)
    AddKeep(keepId, bgContext)
end
