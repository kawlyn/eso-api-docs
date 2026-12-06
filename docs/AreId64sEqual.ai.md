+++
title = "AreId64sEqual"
api_version = "101051"
category = "General"
+++

# AreId64sEqual

Returns whether two 64-bit IDs are equal.

## Signature

```lua
AreId64sEqual(id64 firstId, id64 secondId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| firstId | id64 | The first ID to compare. |
| secondId | id64 | The second ID to compare. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| areEqual | bool | True if the IDs are equal, false otherwise. |

## Example

```lua
if AreId64sEqual(campaignKey, self:GetCampaignKey()) then
    -- IDs match
end
