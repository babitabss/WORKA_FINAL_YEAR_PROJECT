from django.contrib import admin
from .models import Company


@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):

    # ===== LIST VIEW =====
    list_display = [
        'name',
        'employer',
        'city',
        'country',
        'industry',
        'company_size',
        'is_verified',
        'created_at'
    ]

    # ===== FILTERS =====
    list_filter = [
        'is_verified',
        'company_size',
        'industry',
        'country',
        'offers_remote',
        'created_at',
    ]

    # ===== SEARCH =====
    search_fields = [
        'name',
        'employer__username',
        'employer__email',
        'city',
        'country',
        'industry',
    ]

    # ===== READ-ONLY FIELDS =====
    readonly_fields = [
        'employer',
        'created_at',
        'updated_at',
    ]

    # ===== FIELDSETS =====
    fieldsets = (
        ('Company Owner', {
            'fields': ('employer',)
        }),
        ('Basic Information', {
            'fields': ('name', 'logo', 'description', 'website')
        }),
        ('Contact Details', {
            'fields': ('contact_email', 'contact_phone')
        }),
        ('Location', {
            'fields': ('country', 'city', 'state_province', 'address', 'postal_code')
        }),
        ('Company Details', {
            'fields': ('company_size', 'industry', 'offers_remote')
        }),
        ('Verification & Status', {
            'fields': ('is_verified',),
            'description': 'Only verified companies appear in public listings'
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    # ===== BULK ACTIONS =====
    actions = ['verify_companies', 'unverify_companies']

    @admin.action(description="Verify selected companies")
    def verify_companies(self, request, queryset):
        """Bulk verify selected companies"""
        updated = queryset.update(is_verified=True)
        self.message_user(
            request,
            f'{updated} company/companies verified successfully.'
        )

    @admin.action(description="Unverify selected companies")
    def unverify_companies(self, request, queryset):
        """Bulk unverify selected companies"""
        updated = queryset.update(is_verified=False)
        self.message_user(
            request,
            f'{updated} company/companies marked as unverified.'
        )

    # ===== LIST OPTIONS =====
    list_per_page = 25
    ordering = ['-created_at']
