+++
title = "GetNumDigSitesForInProgressAntiquity"
api_version = "101051"
category = "General"
+++

# GetNumDigSitesForInProgressAntiquity

Returns the number of dig sites for a specific in-progress antiquity.

## Signature

```lua
GetNumDigSitesForInProgressAntiquity(*luaindex* _inProgressAntiquityIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| inProgressAntiquityIndex | luaindex | The index of the in-progress antiquity. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numDigSitesForInProgressAntiquity | integer | The number of dig sites for the specified antiquity. |

## Example

```lua
local antiquityIndex = 1
local numDigSites = GetNumDigSitesForInProgressAntiquity(antiquityIndex)
print("Number of dig sites:", numDigSites)
