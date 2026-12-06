+++
title = "DoesTributeCardHaveSetbackMechanic"
api_version = "101051"
category = "General"
+++

# DoesTributeCardHaveSetbackMechanic

Checks if a tribute card has a setback mechanic based on its definition ID.

## Signature

```lua
DoesTributeCardHaveSetbackMechanic(cardDefId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| cardDefId | integer | The definition ID of the tribute card. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasSetbackMechanic | bool | True if the card has a setback mechanic, false otherwise. |

## Example

```lua
local hasSetback = DoesTributeCardHaveSetbackMechanic(cardDefId)
