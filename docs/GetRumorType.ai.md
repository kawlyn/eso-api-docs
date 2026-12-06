+++
title = "GetRumorType"
api_version = "101051"
category = "General"
+++

# GetRumorType

Returns the type of a rumor based on the provided rumor ID.

## Signature

```lua
GetRumorType(integer rumorId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rumorId | integer | The ID of the rumor to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| rumorType | [RumorType|#RumorType] | The type of the rumor. |

## Example

```lua
local rumorType = GetRumorType(rumorId)
