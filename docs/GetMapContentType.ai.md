+++
title = "GetMapContentType"
api_version = "101051"
category = "General"
+++

# GetMapContentType

Returns the content type of the current map.

## Signature

```lua
GetMapContentType()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| mapContentType | MapContentType | The content type of the current map. |

## Example

```lua
local mapContentType = GetMapContentType()
if mapContentType == MAP_CONTENT_DUNGEON then
    -- Logic for dungeon content
end
