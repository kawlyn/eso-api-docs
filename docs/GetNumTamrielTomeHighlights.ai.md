+++
title = "GetNumTamrielTomeHighlights"
api_version = "101051"
category = "General"
+++

# GetNumTamrielTomeHighlights

Returns the number of highlights for a specific Tamriel Tome ID.

## Signature

```lua
GetNumTamrielTomeHighlights(*integer* _tamrielTomeId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| tamrielTomeId | integer | The ID of the Tamriel Tome. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numHighlights | integer | The number of highlights for the specified Tamriel Tome ID. |

## Example

```lua
local count = GetNumTamrielTomeHighlights(tamrielTomeId)
