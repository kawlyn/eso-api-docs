+++
title = "GetTributeTriggerDescription"
api_version = "101051"
category = "General"
+++

# GetTributeTriggerDescription

Returns the text description of a tribute trigger based on the provided trigger ID.

## Signature

```lua
GetTributeTriggerDescription(*integer* _triggerId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| triggerId | integer | The ID of the tribute trigger. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| description | string | The text description of the tribute trigger. |

## Example

```lua
local triggerText = GetTributeTriggerDescription(triggerMechanic.id)
triggerSection:AddLine(triggerText, self:GetStyle("tributeBodyText"))
