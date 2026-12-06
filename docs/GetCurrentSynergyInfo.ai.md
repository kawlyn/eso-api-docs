+++
title = "GetCurrentSynergyInfo"
api_version = "101051"
category = "General"
+++

# GetCurrentSynergyInfo

Retrieves information about the currently available synergy ability.

## Signature

```lua
GetCurrentSynergyInfo()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasSynergy | bool | Indicates whether a synergy is available. |
| synergyName | string | The name of the synergy. |
| iconFilename | textureName | The filename of the synergy icon. |
| prompt | string | The prompt text for the synergy. |
| priority | integer | The priority of the synergy. |

## Example

```lua
local hasSynergy, synergyName, iconFilename, prompt, priority = GetCurrentSynergyInfo()
if hasSynergy then
    print("Synergy available: " .. synergyName)
end
