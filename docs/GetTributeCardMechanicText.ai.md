+++
title = "GetTributeCardMechanicText"
api_version = "101051"
category = "General"
+++

# GetTributeCardMechanicText

Returns the text string for a specific mechanic on a tribute card based on the provided definition ID, activation source, and index.

## Signature

```lua
GetTributeCardMechanicText(cardDefId, activationSource, mechanicIndex, prependIcon)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| cardDefId | integer | The definition ID of the tribute card. |
| activationSource | [TributeMechanicActivationSource|#TributeMechanicActivationSource] | The source of the mechanic activation. |
| mechanicIndex | luaindex | The index of the mechanic to retrieve. |
| prependIcon | bool | Whether to prepend the mechanic icon to the text. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| mechanicText | string | The text string for the mechanic. |

## Example

```lua
local mechanicText = GetTributeCardMechanicText(cardDefId, TRIBUTE_MECHANIC_ACTIVATION_SOURCE_PLAYER, 1, true)
