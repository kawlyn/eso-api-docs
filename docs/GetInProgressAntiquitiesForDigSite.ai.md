+++
title = "GetInProgressAntiquitiesForDigSite"
api_version = "101051"
category = "General"
+++

# GetInProgressAntiquitiesForDigSite

Returns a list of antiquity IDs currently in progress for the specified dig site.

## Signature

```lua
GetInProgressAntiquitiesForDigSite(*integer* _digSiteId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| digSiteId | integer | The ID of the dig site to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| antiquityId | integer | The ID of an antiquity currently in progress for the specified dig site. |

## Example

```lua
local antiquityIds = { GetInProgressAntiquitiesForDigSite(digSiteId) }
for index, antiquityId in ipairs(antiquityIds) do
    local antiquityData = ANTIQUITY_DATA_MANAGER:GetAntiquityData(antiquityId)
    if antiquityData then
        -- Process antiquity data
    end
end
