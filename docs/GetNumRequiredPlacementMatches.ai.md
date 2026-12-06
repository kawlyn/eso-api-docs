+++
title = "GetNumRequiredPlacementMatches"
api_version = "101051"
category = "General"
+++

# GetNumRequiredPlacementMatches

Returns the number of placement matches required for a specific campaign.

## Signature

```lua
GetNumRequiredPlacementMatches(*id64:nilable* _campaignKey_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignKey | id64:nilable | The campaign key. If nil, uses the current campaign. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| requiredMatches | integer | The number of placement matches required. |

## Example

```lua
local numRequiredPlacementMatches = GetNumRequiredPlacementMatches(campaignKey)
self.progressionBar:SetMaxSegments(numRequiredPlacementMatches)
