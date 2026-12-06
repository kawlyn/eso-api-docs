+++
title = "GetMapBlobNameInfo"
api_version = "101051"
category = "General"
+++

# GetMapBlobNameInfo

Retrieves information about a map blob, including its name, normalized coordinates, width, and scale.

## Signature

```lua
GetMapBlobNameInfo(*luaindex* _blobIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| blobIndex | luaindex | The index of the map blob. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| locationName | string | The name of the location. |
| normalizedX | number | The normalized X coordinate. |
| normalizedZ | number | The normalized Z coordinate. |
| normalizedWidth | number | The normalized width of the blob. |
| scale | number | The scale of the blob. |

## Example

```lua
for blobIndex = 1, GetNumMapBlobs() do
    local locationName, normalizedLocX, normalizedLocY, normalizedWidth, nameScale = GetMapBlobNameInfo(blobIndex)
    if locationName ~= "" then
        -- Logic to handle blob name
    end
end
