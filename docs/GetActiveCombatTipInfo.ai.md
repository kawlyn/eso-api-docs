+++
title = "GetActiveCombatTipInfo"
api_version = "101051"
category = "General"
+++

# GetActiveCombatTipInfo

Retrieves the name, text, and icon path for a specific active combat tip ID.

## Signature

```lua
GetActiveCombatTipInfo(*integer* _activeCombatTipId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| activeCombatTipId | integer | The ID of the combat tip to retrieve information for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the combat tip. |
| tipText | string | The text content of the combat tip. |
| iconPath | string | The file path to the icon associated with the combat tip. |

## Example

```lua
if not activeCombatTipId then
    return
end

local name, tipText, iconPath = GetActiveCombatTipInfo(activeCombatTipId)
self.tipText:SetText(tipText)
self.tipText:ClearAnchors()

if iconPath ~= "" then
