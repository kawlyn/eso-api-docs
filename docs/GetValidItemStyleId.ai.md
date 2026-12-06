+++
title = "GetValidItemStyleId"
api_version = "101051"
category = "General"
+++

# GetValidItemStyleId

Returns the valid item style ID for the specified index.

## Signature

```lua
GetValidItemStyleId(luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the item style to retrieve. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| validItemStyle | integer | The ID of the valid item style at the specified index. |

## Example

```lua
for itemStyleIndex = 1, GetNumValidItemStyles() do
    local validItemStyleId = GetValidItemStyleId(itemStyleIndex)
    if validItemStyleId > 0 then
        local styleItemLink = GetItemStyleMaterialLink(validItemStyleId)
    end
end
