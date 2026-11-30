# Automatically generated file. DO NOT MODIFY
#

PRODUCT_SOONG_NAMESPACES += \
    $(LOCAL_PATH)

PRODUCT_PACKAGES += \
    FDroid \
    GooglePartnerSetup \
    GoogleServicesFramework \
    additional_repos.json \
    allowed_apex_com.google.android.gmssystem.xml \
    default-permissions-google.xml \
    gms_fsverity_cert.der \
    google-hiddenapi-package-allowlist.xml \
    google.xml \
    privapp-permissions-google-product.xml \
    privapp-permissions-google-system_ext.xml

PRODUCT_PACKAGES += \
    gapps.rc \
    sysconfig-mtg.xml

ifeq ($(TARGET_IS_GROUPER),)
PRODUCT_PACKAGES += \
    Wellbeing \
    wellbeing.xml
endif

PRODUCT_SOONG_NAMESPACES += \
    vendor/gapps/overlay

PRODUCT_PACKAGES += \
    GmsOverlay \
    GmsSettingsOverlay \
    GmsSettingsProviderOverlay \
    GmsSetupWizardOverlay
