+++
title = "GetUnitSilhouetteTexture"
api_version = "101051"
category = "General"
+++

# GetUnitSilhouetteTexture

Returns the texture path for the silhouette of the specified unit.

## Signature

```lua
GetUnitSilhouetteTexture(*string* _unitTag_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag of the character. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| icon | string | The texture path for the unit's silhouette. |

## Example

```lua
ZO_CharacterPaperDoll:SetTexture(GetUnitSilhouetteTexture(unitTag))
