+++
title = "GetRumorBackgroundText"
api_version = "101051"
category = "General"
+++

# GetRumorBackgroundText

Retrieves the background text associated with a specific rumor ID.

## Signature

```lua
GetRumorBackgroundText(integer rumorId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rumorId | integer | The ID of the rumor. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| backgroundText | string | The background text for the rumor. |

## Example

```lua
local text = GetRumorBackgroundText(rumorId)
