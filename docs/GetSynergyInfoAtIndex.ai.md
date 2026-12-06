+++
title = "GetSynergyInfoAtIndex"
api_version = "101051"
category = "General"
+++

# GetSynergyInfoAtIndex

Returns information about a synergy at a specific index, including its name, icon, prompt, priority, ability ID, and usage status.

## Signature

```lua
GetSynergyInfoAtIndex(synergyIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| synergyIndex | luaindex | The index of the synergy in the list. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| synergyName | string | The name of the synergy. |
| iconFilename | textureName | The filename of the synergy icon. |
| prompt | string | The prompt text for the synergy. |
| priority | integer | The priority of the synergy. |
| synergyAbilityId | integer | The ability ID of the synergy. |
| canBeUsed | bool | Whether the synergy can be used. |

## Example

No examples found in call sites.
