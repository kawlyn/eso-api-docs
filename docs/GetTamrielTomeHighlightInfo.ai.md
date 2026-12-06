+++
title = "GetTamrielTomeHighlightInfo"
api_version = "101051"
category = "General"
+++

# GetTamrielTomeHighlightInfo

Retrieves the title and text for a specific highlight in a Tamriel Tome.

## Signature

```lua
GetTamrielTomeHighlightInfo(integer tamrielTomeId, luaindex highlightIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| tamrielTomeId | integer | The ID of the Tamriel Tome. |
| highlightIndex | luaindex | The index of the highlight to retrieve. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| title | string | The title of the highlight. |
| text | string | The text of the highlight. |

## Example

```lua
local title, text = GetTamrielTomeHighlightInfo(tamrielTomeId, highlightIndex)
