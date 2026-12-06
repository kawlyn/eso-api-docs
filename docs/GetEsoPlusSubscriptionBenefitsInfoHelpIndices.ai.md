+++
title = "GetEsoPlusSubscriptionBenefitsInfoHelpIndices"
api_version = "101051"
category = "General"
+++

# GetEsoPlusSubscriptionBenefitsInfoHelpIndices

Returns the help indices for ESO Plus subscription benefits information.

## Signature

```lua
GetEsoPlusSubscriptionBenefitsInfoHelpIndices()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| helpCategoryIndex | luaindex:nilable | The help category index for ESO Plus subscription benefits info. |
| helpIndex | luaindex:nilable | The help index for ESO Plus subscription benefits info. |

## Example

```lua
local helpCategoryIndex
local helpIndex
if isSubscriber then
    helpCategoryIndex, helpIndex = GetEsoPlusSubscriptionBenefitsInfoHelpIndices()
end
