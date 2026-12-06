+++
title = "GetTributeCardUpgradeHintText"
api_version = "101051"
category = "General"
+++

# GetTributeCardUpgradeHintText

Returns the hint text for a specific tribute card upgrade based on the patron ID and card index.

## Signature

```lua
GetTributeCardUpgradeHintText(integer patronId, luaindex cardIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| patronId | integer | The ID of the patron. |
| cardIndex | luaindex | The index of the card. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| updateHintText | string | The hint text for the card upgrade. |

## Example

```lua
local hint = GetTributeCardUpgradeHintText(patronId, cardIndex)
