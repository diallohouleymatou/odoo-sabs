from odoo import models, fields, api
import re
import uuid


class SaleOrder(models.Model):
    _inherit = "sale.order"

    @api.model
    def create(self, vals):
        """
        Génère automatiquement le champ `name` (référence) si non fourni ou égal à '/'.

        Format par défaut : SO/<PARTNERCODE>/<YYYYMMDD>/<NNNN>
        - PARTNERCODE : jusqu'à 6 caractères (lettres/chiffres) issus du champ `ref` du partenaire
                        ou du nom si `ref` absent.
        - YYYYMMDD : date du jour (contexte utilisateur)
        - NNNN : séquence courte (ir.sequence code 'sale.order.ref') pour garantir l'unicité
        """
        if not vals.get("name") or vals.get("name") == "/":
            # partner code
            pcode = "NOPART"
            if vals.get("partner_id"):
                partner = self.env["res.partner"].browse(vals.get("partner_id"))
                raw = (partner.ref or partner.name or "PART").upper()
                raw = re.sub(r"[^A-Z0-9]", "", raw)
                pcode = raw[:6] or "P"

            # date
            date_obj = fields.Date.context_today(self)
            date_fmt = date_obj.strftime("%Y%m%d") if date_obj else ""

            # séquence Odoo standard (utilise la séquence de base de sale.order)
            seq = self.env['ir.sequence'].next_by_code('sale.order') or '00000001'
            seq = str(seq)

            # nom de l'entreprise
            company_name = "NOCO"
            if vals.get("company_id"):
                company = self.env['res.company'].browse(vals.get("company_id"))
                if company and company.name:
                    company_name = re.sub(r"[^A-Z0-9]", "", company.name.upper())[:6]
            else:
                # fallback sur la société courante
                company = self.env.company
                if company and company.name:
                    company_name = re.sub(r"[^A-Z0-9]", "", company.name.upper())[:6]

            vals["name"] = "SO/%s/%s/%s/%s" % (pcode, date_fmt, company_name, seq)

        return super(SaleOrder, self).create(vals)
