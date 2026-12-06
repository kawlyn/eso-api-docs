+++
title = "GetTamrielTomePremiumUpgradeBackgroundFileIndex"
api_version = "101051"
category = "General"
+++

# GetTamrielTomePremiumUpgradeBackgroundFileIndex

Returns the file index for the premium upgrade background texture associated with the specified Tamriel Tome ID.

## Signature

```lua
GetTamrielTomePremiumUpgradeBackgroundFileIndex(tamrielTomeId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| tamrielTomeId | integer | The ID of the Tamriel Tome. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| premiumUpgradeBackgroundFileIndex | textureName | The file index for the premium upgrade background texture. |

## Example

```lua
local selectedTomeId = TAMRIEL_TOMES_MANAGER:GetSelectedTomeId()
local backgroundFile = GetTamrielTomePremiumUpgradeBackgroundFileIndex(selectedTomeId)
if backgroundFile then
    self.imageControl:SetTexture(backgroundFile)
end
