+++
title = "DoesPlatformStoreUseExternalLinks"
api_version = "101051"
category = "General"
+++

# DoesPlatformStoreUseExternalLinks

Returns true if the platform store uses external links, otherwise returns false.

## Signature

```lua
DoesPlatformStoreUseExternalLinks()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| usesExternalLinks | bool | True if the platform store uses external links, otherwise false. |

## Example

```lua
if DoesPlatformStoreUseExternalLinks() then
    OpenURLByType(APPROVED_URL_ESO_ACCOUNT_STORE)
else
    ShowPlatformESOCrownPacksUI()
end
