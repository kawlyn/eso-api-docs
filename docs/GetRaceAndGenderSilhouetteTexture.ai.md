+++
title = "GetRaceAndGenderSilhouetteTexture"
api_version = "101051"
category = "General"
+++

# GetRaceAndGenderSilhouetteTexture

Returns the texture path for the silhouette of a specific race and gender.

## Signature

```lua
GetRaceAndGenderSilhouetteTexture(*integer* _raceDefId_, *[Gender|#Gender]* _gender_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| raceDefId | integer | The definition ID of the race. |
| gender | [Gender|#Gender] | The gender of the entity. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| icon | string | The path to the silhouette texture. |

## Example

```lua
local texture = GetRaceAndGenderSilhouetteTexture(raceId, gender)
