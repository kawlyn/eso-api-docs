+++
title = "GetTributePatronIdAtIndex"
api_version = "101051"
category = "General"
+++

# GetTributePatronIdAtIndex

Returns the unique identifier for a Tribute patron at a specific index.

## Signature

```lua
GetTributePatronIdAtIndex(*luaindex* _index_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the patron in the list. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| patronId | integer | The unique identifier of the patron. |

## Example

```lua
local numPatrons = GetNumTributePatrons()
for patronIndex = 1, numPatrons do
    local patronId = GetTributePatronIdAtIndex(patronIndex)
    print(patronId)
end
