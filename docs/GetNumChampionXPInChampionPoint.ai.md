+++
title = "GetNumChampionXPInChampionPoint"
api_version = "101051"
category = "General"
+++

# GetNumChampionXPInChampionPoint

Returns the experience required to reach the next champion point.

## Signature

```lua
GetNumChampionXPInChampionPoint(*integer* _championPointsEarned_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| championPointsEarned | integer | The number of champion points earned. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| maxExp | integer:nilable | The experience required to reach the next champion point, or nil if the next point does not exist. |

## Example

```lua
local championXpToNextPoint = GetNumChampionXPInChampionPoint(10)
