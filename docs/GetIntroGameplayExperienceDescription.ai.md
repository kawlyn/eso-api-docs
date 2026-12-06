+++
title = "GetIntroGameplayExperienceDescription"
api_version = "101051"
category = "General"
+++

# GetIntroGameplayExperienceDescription

Retrieves the description text for the intro gameplay experience.

## Signature

```lua
GetIntroGameplayExperienceDescription()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| description | string | The description text for the intro gameplay experience. |

## Example

```lua
local descriptionText = GetIntroGameplayExperienceDescription()
self.gameplayDescriptionLabel:SetText(descriptionText)
